import streamlit as st
from uuid import uuid4
from datetime import date
from ai.briefly_ai.ingest.processor import DocumentProcessor
from ai.briefly_ai.features.brief import BriefAnalyzer
from ai.briefly_ai.features.rubric import RubricAnalyzer
from ai.briefly_ai.features.planner import Planner
from ai.briefly_ai.features.ask import AskEngine
from ai.briefly_ai.features.review import ReviewEngine
from ai.briefly_ai.rag.chunker import chunk_document
from ai.briefly_ai.pii import redact_pii
from ai.briefly_ai.llm.client import GeminiClient
from ai.briefly_ai.exceptions import DocumentParseError
from ai.briefly_ai.speech.transcriber import SpeechTranscriber
from frontend.theme import css
from frontend.pdfgen import make_pdf

def _get_llm():
    try:
        from backend.briefly_backend.config import get_settings
        settings=get_settings()
        if settings["GEMINI_API_KEY"]:
            return GeminiClient(settings["GEMINI_API_KEY"],settings["GEMINI_MODEL"])
    except Exception as exc:
        st.session_state["llm_error"]=str(exc)
    return None

def _new_assignment(title="My assignment"):
    item={"id":str(uuid4()),"title":title,"brief":"","rubric":"","draft":"","chunks":[],"plan":None,"summary":None,"criteria":[],"review":None}
    st.session_state.assignments[item["id"]]=item
    st.session_state.active=item["id"]

def _init():
    st.session_state.setdefault("assignments",{})
    st.session_state.setdefault("active",None)
    st.session_state.setdefault("theme","Light")
    st.session_state.setdefault("chat",[])
    st.session_state.setdefault("llm_error",None)

def _read_panel(item,processor,llm):
    st.subheader("Read — understand your brief")
    upload=st.file_uploader("Upload your brief (PDF, DOCX, TXT, or MD)",type=["pdf","docx","txt","md"],key="brief_upload_"+item["id"])
    pasted=st.text_area("Or paste the brief text",height=160,key="brief_text_"+item["id"])
    if st.button("Save and explain brief",type="primary",key="explain_"+item["id"]):
        try:
            if upload:
                parsed=processor.parse(upload.name,upload.getvalue())
                item["brief"]=parsed.text
                item["chunks"]=chunk_document(redact_pii(parsed.text),source=upload.name)
            elif pasted.strip():
                item["brief"]=pasted.strip()
                item["chunks"]=chunk_document(item["brief"],source="Pasted brief")
            else:
                st.warning("Upload a document or paste the brief first.")
                return
            item["summary"]=BriefAnalyzer(llm).analyze(item["brief"])
            st.success("Brief saved and broken down.")
        except DocumentParseError as exc:
            st.error(str(exc))
    if item.get("brief"):
        summary=item.get("summary") or BriefAnalyzer(llm).analyze(item["brief"])
        st.markdown("#### Your brief breakdown")
        st.write(summary["main_job"])
        left,right=st.columns(2)
        left.metric("Possible deadline",summary.get("due_date") or "Not detected")
        right.metric("Word count",summary.get("word_count") or "Not detected")
        if summary.get("submission_format"): st.write("**Submission format:** "+summary["submission_format"])
        st.markdown("**Deliverables**")
        for line in summary["deliverables"] or ["Check the brief and list each required output."]:
            st.write("• "+line)
        st.markdown("**First steps**")
        for line in summary["steps"]: st.write("• "+line)
        st.write("**Words to watch:** "+(", ".join(summary["words_to_watch"]) or "None detected"))

def _rubric_panel(item,processor):
    st.subheader("Marking — translate the rubric")
    source=st.radio("Rubric source",["Separate rubric file","Inside my brief"],horizontal=True,key="rubric_source_"+item["id"])
    rubric_file=st.file_uploader("Upload rubric (PDF, DOCX, TXT)",type=["pdf","docx","txt"],key="rubric_upload_"+item["id"]) if source=="Separate rubric file" else None
    pasted=st.text_area("Or paste rubric text",height=120,key="rubric_text_"+item["id"])
    if st.button("Build rubric checklist",type="primary",key="build_rubric_"+item["id"]):
        try:
            if rubric_file: item["rubric"]=processor.parse(rubric_file.name,rubric_file.getvalue()).text
            elif pasted.strip(): item["rubric"]=pasted.strip()
            elif source=="Inside my brief": item["rubric"]=item["brief"]
            else:
                st.warning("Upload or paste the rubric first.")
                return
            item["criteria"]=RubricAnalyzer().analyze(item["rubric"])
        except DocumentParseError as exc: st.error(str(exc))
    if item.get("criteria"):
        st.metric("Rubric percentage allocated",str(sum(x["weight"] for x in item["criteria"]))+"%")
        for i,criterion in enumerate(item["criteria"]):
            with st.expander(f'{criterion["criterion"]} — {criterion["weight"]}%'):
                st.write("**What to do:** "+criterion["what_to_do"])
                st.write("**How to approach it:** "+criterion["how_to_earn_marks"])
                st.checkbox("I understand this criterion",key=f'criterion_{item["id"]}_{i}')
        st.markdown("**Before submission**")
        for j,label in enumerate(["I have checked each criterion.","I have evidence for the points I make.","I have followed the submission instructions."]):
            st.checkbox(label,key=f'rubric_check_{item["id"]}_{j}')

def _plan_panel(item):
    st.subheader("Plan — make a realistic schedule")
    due=st.date_input("Deadline (optional)",value=date.today(),key="due_"+item["id"])
    hours=st.number_input("Study hours available each week",min_value=1,max_value=60,value=5,key="hours_"+item["id"])
    size=st.select_slider("Assignment size",options=["Small","Medium","Big"],value="Medium",key="size_"+item["id"])
    if st.button("Create my plan",type="primary",key="create_plan_"+item["id"]):
        item["plan"]=Planner().make_plan(size,hours,due.isoformat())
    if item.get("plan"):
        plan=item["plan"]
        st.metric("Estimated focused time",f'{plan["total_hours"]} hours')
        if plan["warning"]: st.warning(plan["warning"])
        for stage in plan["stages"]:
            st.write(f'{stage["name"]} — {stage["hours"]} hours')
            st.progress(stage["share"])
        pdf=make_pdf("Briefly — Assignment plan",[f'{stage["name"]}: {stage["hours"]} hours' for stage in plan["stages"]])
        st.download_button("Download plan as PDF",pdf,file_name="briefly-plan.pdf",mime="application/pdf")

def _ask_panel(item,llm):
    st.subheader("Ask — questions grounded in your documents")
    st.caption("Answers use your uploaded brief and class notes. Sources are identified with chunk IDs.")
    notes=st.file_uploader("Add class notes",type=["pdf","docx","txt"],key="notes_"+item["id"])
    if notes and st.button("Add notes to my sources",key="add_notes_"+item["id"]):
        try:
            parsed=DocumentProcessor().parse(notes.name,notes.getvalue())
            item["chunks"].extend(chunk_document(redact_pii(parsed.text),source=notes.name))
            st.success("Notes added.")
        except DocumentParseError as exc: st.error(str(exc))
    history=item.setdefault("chat_messages",[])
    for message in history:
        with st.chat_message(message["role"]):
            st.write(message["content"])
            if message.get("citations"): st.caption("Sources: "+", ".join(message["citations"]))
    question=st.text_input("What would you like clarified?",key="ask_question_"+item["id"],placeholder="What does the brief say about the deadline?")
    col1,col2=st.columns([1,1])
    with col1:
        ask_clicked=st.button("Ask Briefly",type="primary",key="ask_button_"+item["id"])
    with col2:
        audio=st.audio_input("Ask with your voice",key="audio_"+item["id"])
    if ask_clicked and question.strip():
        result=AskEngine(llm).ask(question,item["chunks"],history)
        history.extend([{"role":"user","content":question},{"role":"assistant","content":result["answer"],"citations":result["citations"]}])
        st.rerun()
    if audio:
        if llm:
            try:
                transcript=SpeechTranscriber(llm).transcribe(audio.getvalue())
                st.write("**Transcribed question:** "+transcript)
                if st.button("Send transcribed question",key="send_voice_"+item["id"]):
                    result=AskEngine(llm).ask(transcript,item["chunks"],history)
                    history.extend([{"role":"user","content":transcript},{"role":"assistant","content":result["answer"],"citations":result["citations"]}])
                    st.rerun()
            except Exception as exc: st.error(str(exc))
        else:
            st.info("Voice transcription needs a configured Gemini API key.")

def _review_panel(item):
    st.subheader("Review — check your own draft")
    st.caption("This is a basic requirements check, not a grade and not a replacement for lecturer feedback.")
    draft=st.text_area("Paste your own draft",value=item.get("draft",""),height=220,key="draft_"+item["id"])
    if st.button("Check my assignment",type="primary",key="review_"+item["id"]):
        item["draft"]=draft
        item["review"]=ReviewEngine().review(draft,item.get("brief",""),item.get("rubric",""))
    if item.get("review"):
        result=item["review"]; metrics=result["metrics"]
        c1,c2,c3=st.columns(3)
        c1.metric("Word count",metrics["word_count"])
        c2.metric("Citation markers",metrics["citation_count"])
        c3.metric("Reference list","Found" if metrics["has_reference_list"] else "Not found")
        for requirement in result["requirements"]:
            st.write(("✅ " if requirement["status"]=="met" else "⚠️ ")+requirement["requirement"])
        st.info("Briefly does not assign marks or rewrite your work. Check your rubric and ask your lecturer if anything is unclear.")

def main():
    st.set_page_config(page_title="Briefly | Assignment Companion",page_icon="📘",layout="wide")
    _init()
    st.markdown(css(st.session_state.theme=="Dark"),unsafe_allow_html=True)
    llm=_get_llm()
    st.title("📘 Briefly")
    st.caption("Understand the task. Plan your work. Submit with confidence.")
    st.info("GUIDE, NOT GENERATE — Briefly helps you understand and organise your own work. It does not write assignments or provide full solutions.")
    with st.sidebar:
        st.subheader("Your workspace")
        if st.button("＋ New assignment",use_container_width=True): _new_assignment()
        for aid,assignment in list(st.session_state.assignments.items()):
            if st.button(("● " if aid==st.session_state.active else "")+assignment["title"],key="select_"+aid,use_container_width=True):
                st.session_state.active=aid
        st.divider()
        page=st.radio("Navigate",["Workspace","Progress","Settings","Help"])
        st.session_state.theme=st.selectbox("Appearance",["Light","Dark"],index=0 if st.session_state.theme=="Light" else 1)
    if page=="Settings":
        st.subheader("Settings")
        st.write("Demo mode stores assignments in this browser session and clears them when the session ends.")
        st.write("Production persistence, account security, notification controls, and personal data export are not yet connected to the Streamlit interface.")
        st.write("Storage used in this session: "+str(sum(len(a.get("brief",""))+len(a.get("rubric","")) for a in st.session_state.assignments.values()))+" characters.")
        return
    if page=="Help":
        st.subheader("Help")
        for q,a in [
          ("What does Briefly do?","It explains briefs, makes rubric checklists, helps plan work, and answers questions from your documents."),
          ("Does it write my assignment?","No. Briefly is designed to guide rather than generate assessed work."),
          ("Which files can I upload?","PDF, DOCX, TXT, and Markdown text files."),
          ("Are its review results grades?","No. They are simple requirement checks, not marking."),
          ("Can I trust every AI answer?","No. Check citations against the source documents and ask your lecturer when uncertain.")
        ]:
            with st.expander(q): st.write(a)
        return
    if page=="Progress":
        st.subheader("Progress overview")
        assignments=list(st.session_state.assignments.values())
        if not assignments: st.info("Create an assignment to begin.")
        for a in assignments:
            completed=sum(bool(a.get(key)) for key in ("brief","criteria","plan","chat_messages","review"))
            st.write("**"+a["title"]+"**")
            st.progress(completed/5)
            st.caption(f"{completed} of 5 workflow steps have activity.")
        return
    if not st.session_state.assignments:
        st.markdown("### Start with an assignment brief")
        st.write("Create an assignment to upload a brief, understand its requirements, check the rubric, build a plan, and ask source-based questions.")
        if st.button("Create my first assignment",type="primary"): _new_assignment("My assignment"); st.rerun()
        return
    aid=st.session_state.active or next(iter(st.session_state.assignments))
    if aid not in st.session_state.assignments: aid=next(iter(st.session_state.assignments))
    st.session_state.active=aid
    item=st.session_state.assignments[aid]
    left,right=st.columns([4,1])
    with left: item["title"]=st.text_input("Assignment name",item["title"],key="title_"+aid)
    with right:
        if st.button("Delete assignment",key="delete_"+aid):
            del st.session_state.assignments[aid]
            st.session_state.active=next(iter(st.session_state.assignments),None)
            st.rerun()
    processor=DocumentProcessor()
    tabs=st.tabs(["1. Read","2. Marking","3. Plan","4. Ask","5. Review"])
    with tabs[0]: _read_panel(item,processor,llm)
    with tabs[1]: _rubric_panel(item,processor)
    with tabs[2]: _plan_panel(item)
    with tabs[3]: _ask_panel(item,llm)
    with tabs[4]: _review_panel(item)
    if st.session_state.llm_error: st.warning("Gemini is unavailable; deterministic demo responses are active. Check the Gemini secret and model setting.")
    st.divider()
    st.caption("Briefly supports student understanding and planning. Your submitted work must remain your own.")
