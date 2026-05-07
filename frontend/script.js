const API_URL = "http://localhost:8000/tasks";

async function fetchTasks() {

    try {

        const response = await fetch(API_URL);

        const tasks = await response.json();

        const taskList = document.getElementById("taskList");

        taskList.innerHTML = "";

        tasks.forEach(task => {

            const li = document.createElement("li");

            li.innerHTML = `
                ${task.title}
                ${task.completed ? "✅" : ""}

                <button onclick="completeTask(${task.id})">
                    Complete
                </button>

                <button onclick="deleteTask(${task.id})">
                    Delete
                </button>
            `;

            taskList.appendChild(li);
        });

    } catch (error) {

        console.error("Error:", error);

        alert("Backend not connected");
    }
}

async function addTask() {

    const input = document.getElementById("taskInput");

    if (!input.value) return;

    await fetch(API_URL, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            title: input.value
        })
    });

    input.value = "";

    fetchTasks();
}

async function completeTask(id) {

    await fetch(`${API_URL}/${id}`, {
        method: "PUT"
    });

    fetchTasks();
}

async function deleteTask(id) {

    await fetch(`${API_URL}/${id}`, {
        method: "DELETE"
    });

    fetchTasks();
}

fetchTasks();