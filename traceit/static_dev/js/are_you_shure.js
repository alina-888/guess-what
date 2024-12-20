let ignoreUnloadWarning = false;

// Устанавливаем флаг при клике на кнопки, которые должны игнорировать предупреждение
document.querySelectorAll('.ignore-warning').forEach((button) => {
    button.addEventListener('click', () => {
        ignoreUnloadWarning = true;
    });
});

// Обработчик события beforeunload
window.addEventListener('beforeunload', (event) => {
    if (ignoreUnloadWarning) {
        // Сбрасываем флаг после использования
        ignoreUnloadWarning = false;
        return; // Выходим без предупреждения
    }
    // Показываем предупреждение
    event.preventDefault();
    event.returnValue = '';
});
