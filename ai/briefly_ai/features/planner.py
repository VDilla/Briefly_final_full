from datetime import date
STAGES=[("Understand",.25),("Research",.15),("Outline",.40),("Review",.12),("Submit",.08)]
class Planner:
    def make_plan(self,size="Medium",weekly_hours=5,due_date=None,word_target=None,assignment_type="report"):
        total={"Small":8,"Medium":18,"Big":32}.get(size,18)
        if word_target: total*=max(.6,min(1.8,word_target/2000))
        total=round(total,1)
        stages=[{"name":name,"share":share,"hours":round(total*share,1),"tasks":[]} for name,share in STAGES]
        warning=None
        if weekly_hours<=0: warning="Set available study hours above zero."
        elif due_date:
            try:
                days=(date.fromisoformat(str(due_date)[:10])-date.today()).days
                if weekly_hours*max(.25,days/7)<total: warning="Your available hours may not fit this plan. Start earlier or adjust weekly hours."
            except ValueError: warning="Check the due date format."
        return {"total_hours":total,"stages":stages,"warning":warning,"section_word_targets":{}}
