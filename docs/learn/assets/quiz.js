// Reusable immediate-feedback retrieval quiz component for /teach lessons
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".quiz-card").forEach((card) => {
    const buttons = Array.from(card.querySelectorAll(".quiz-options button"));
    const feedback = card.querySelector(".quiz-feedback");
    buttons.forEach((btn) => {
      btn.addEventListener("click", () => {
        buttons.forEach((b) => {
          b.disabled = true;
          if (b.dataset.correct === "true") b.classList.add("correct");
        });
        const isCorrect = btn.dataset.correct === "true";
        if (!isCorrect) btn.classList.add("wrong");
        feedback.textContent = (isCorrect ? "Correct: " : "Not quite: ") + card.dataset.explanation;
        feedback.classList.add("visible");
      });
    });
  });
});
