let tasks = [];

function addTask() {

    const title = document.getElementById("title").value.trim();
    const due_date = document.getElementById("due_date").value.trim();
    const hours = parseInt(document.getElementById("hours").value);
    const importance = parseInt(document.getElementById("importance").value);
    const deps = document.getElementById("dependencies").value
                    .split(",")
                    .map(x => x.trim())
                    .filter(x => x !== "");

    // --- VALIDATION ---
    if (!title) {
        alert("Title is required!");
        return;
    }
    if (!due_date) {
        alert("Due date is required!");
        return;
    }
    if (isNaN(hours) || hours <= 0) {
        alert("Estimated hours must be a positive number");
        return;
    }
    if (isNaN(importance) || importance < 1 || importance > 10) {
        alert("Importance must be between 1 and 10");
        return;
    }

    // Add task
    tasks.push({
        title,
        due_date,
        estimated_hours: hours,
        importance,
        dependencies: deps
    });

    alert("Task added!");
}


async function analyzeTasks() {
    // If JSON is pasted, override tasks
    const jsonText = document.getElementById("jsonInput").value.trim();
    if (jsonText !== "") {
        try {
            tasks = JSON.parse(jsonText);
        } catch (e) {
            alert("Invalid JSON!");
            return;
        }
    }

    const response = await fetch("http://127.0.0.1:8000/api/tasks/analyze/", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(tasks)
});


    const data = await response.json();
    displayResults(data.sorted_tasks);
}

function displayResults(list) {
    const container = document.getElementById("results");
    container.innerHTML = "";

    list.forEach(task => {
        let priorityClass =
            task.score >= 80 ? "high" :
            task.score >= 50 ? "medium" : "low";

        const card = document.createElement("div");
        card.classList.add("task-card", priorityClass);

        card.innerHTML = `
            <h3>${task.title}</h3>
            <p><strong>Score:</strong> ${task.score}</p>
            <p><strong>Due:</strong> ${task.due_date}</p>
            <p><strong>Importance:</strong> ${task.importance}</p>
            <p><strong>Estimated Hours:</strong> ${task.estimated_hours}</p>
            <p><strong>Dependencies:</strong> ${task.dependencies.join(", ")}</p>
        `;

        container.appendChild(card);
    });
}
