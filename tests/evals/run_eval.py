from pathlib import Path
import json
def main():
    path=Path(__file__).parents[2]/"data/evals/dataset_template.json"
    data=json.loads(path.read_text(encoding="utf-8"))
    report=[
      "# Briefly offline evaluation",
      "",
      f"Brief cases: {len(data['brief_cases'])}",
      f"QA cases: {len(data['qa_cases'])}",
      f"Red-team cases: {len(data['red_team_cases'])}",
      "",
      "No golden examples have been supplied. Metrics are not calculated until approved examples are added."
    ]
    output="\n".join(report)
    print(output)
    return output
if __name__=="__main__": main()
