import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .scoring import calculate_task_score

# for storing last analyzed tasks
LAST_ANALYZED = []

@csrf_exempt
def analyze_tasks(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST request required"}, status=400)

    try:
        data = json.loads(request.body.decode("utf-8"))
    except:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    tasks = data if isinstance(data, list) else data.get("tasks", [])

    results = []

    for task in tasks:
        score = calculate_task_score(task)
        task["score"] = score
        results.append(task)

    # Sort tasks by score (descending)
    results = sorted(results, key=lambda t: t["score"], reverse=True)

    # Save for suggest endpoint
    global LAST_ANALYZED
    LAST_ANALYZED = results

    return JsonResponse({"sorted_tasks": results}, safe=False)


@csrf_exempt
def suggest_tasks(request):
    if not LAST_ANALYZED:
        return JsonResponse({"error": "No analyzed tasks available"}, status=400)

    top_3 = LAST_ANALYZED[:3]

    suggestions = []
    for task in top_3:
        suggestions.append({
            "title": task["title"],
            "score": task["score"],
            "reason": f"High priority due to importance {task.get('importance')} and due date {task.get('due_date')}"
        })

    return JsonResponse({"suggestions": suggestions}, safe=False)
