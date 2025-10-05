// Simple JavaScript for accordion behavior
    document.addEventListener('DOMContentLoaded', function() {
      const questions = document.querySelectorAll('.faq-question');
      questions.forEach(question => {
        question.addEventListener('click', function() {
          const currentlyActive = document.querySelector('.faq-question.active');
          if (currentlyActive && currentlyActive !== question) {
            currentlyActive.classList.remove('active');
            currentlyActive.nextElementSibling.style.maxHeight = 0;
          }
          question.classList.toggle('active');
          const answer = question.nextElementSibling;
          if (question.classList.contains('active')) {
            answer.style.maxHeight = answer.scrollHeight + "px";
          } else {
            answer.style.maxHeight = 0;
          }
        });
      });
    });