import json
from baseline_matcher import keyword_match
from gemini_matcher import llm_match
from evaluator import evaluate_predictions


def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def find_by_id(items, key, value):
    for item in items:
        if item.get(key) == value:
            return item
    return None


def main():
    students = load_json("data/students.json")
    jobs = load_json("data/jobs.json")
    labels = load_json("data/labels.json")

    baseline_true = []
    baseline_pred = []

    llm_true = []
    llm_pred = []

    all_results = []

    for label in labels:
        student = find_by_id(students, "student_id", label["student_id"])
        job = find_by_id(jobs, "job_id", label["job_id"])

        if student is None or job is None:
            continue

        true_label = label["true_label"]

        baseline_result = keyword_match(student, job)
        llm_result = llm_match(student, job)

        baseline_true.append(true_label)
        baseline_pred.append(baseline_result["suitability"])

        llm_true.append(true_label)
        llm_pred.append(llm_result["suitability"])

        all_results.append({
            "student_id": student["student_id"],
            "job_id": job["job_id"],
            "true_label": true_label,
            "baseline_result": baseline_result,
            "llm_result": llm_result
        })

    baseline_metrics = evaluate_predictions(baseline_true, baseline_pred)
    llm_metrics = evaluate_predictions(llm_true, llm_pred)

    final_output = {
        "baseline_metrics": baseline_metrics,
        "llm_metrics": llm_metrics,
        "results": all_results
    }

    with open("results/sample_results.json", "w", encoding="utf-8") as file:
        json.dump(final_output, file, indent=2, ensure_ascii=False)

    print("Experiment completed successfully.")
    print("Baseline Metrics:")
    print(baseline_metrics)
    print("LLM Metrics:")
    print(llm_metrics)
    print("Results saved to results/sample_results.json")


if __name__ == "__main__":
    main()