function addProject() {
    const container = document.getElementById("projects-section");

    const projectNumber = container.querySelectorAll(".project-block").length + 1;

    const projectBlock = document.createElement("div");
    projectBlock.className = "project-block";

    projectBlock.innerHTML = `
        <button type="button" class="remove-btn" onclick="removeProject(this)">×</button>
        <label for="projectName${projectNumber}">Project ${projectNumber} Title:</label>
        <input type="text" id="projectName${projectNumber}" name="project[]" required>

        <label for="projectDesc${projectNumber}">Project ${projectNumber} Description:</label>
        <textarea id="projectDesc${projectNumber}" name="description[]" required></textarea>
    `;

    container.appendChild(projectBlock);
}

function removeProject(button) {
    const projectBlock = button.parentElement;
    projectBlock.remove();

    const container = document.getElementById("projects-section");
    const blocks = container.querySelectorAll(".project-block");

    blocks.forEach((block, index) => {
        const number = index + 1;
        block.querySelectorAll("label")[0].textContent = `Project ${number} Title:`;
        block.querySelectorAll("input")[0].id = `projectName${number}`;
        block.querySelectorAll("textarea")[0].id = `projectDesc${number}`;
        block.querySelectorAll("label")[1].textContent = `Project ${number} Description:`;
    });
}
