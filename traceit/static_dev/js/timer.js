document.addEventListener("DOMContentLoaded", () => {
    let remainingTime = roundTime; // Время раунда в секундах
    const timerElement = document.getElementById("timer");
    const saveButton = document.getElementById("save"); // Кнопка "Сохранить"
  
    const updateTimer = () => {
      if (remainingTime <= 0) {
        // Инициировать нажатие на кнопку "Сохранить"
        saveButton.click();
      } else {
        timerElement.textContent = `Времени осталось: ${remainingTime} секунд`;
        remainingTime--;
      }
    };
  
    // Запускаем таймер с интервалом 1 секунда
    setInterval(updateTimer, 1000);
  
    // Первоначальное обновление для отображения оставшегося времени
    updateTimer();
  });
  