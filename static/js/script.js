console.log("Event Manager Loaded");

document.addEventListener("DOMContentLoaded", () => {
    const buttons = document.querySelectorAll(".btn");

    buttons.forEach(btn => {
        btn.addEventListener("mouseover", () => {
            btn.style.opacity = "0.8";
        });

        btn.addEventListener("mouseout", () => {
            btn.style.opacity = "1";
        });
    });
});