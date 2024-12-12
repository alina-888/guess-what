const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
const colorPicker = document.getElementById('color');
const sizeInput = document.getElementById('size');
const eraserButton = document.getElementById('eraser');
const saveButton = document.getElementById('save');
let drawing = false;
let currentColor = colorPicker.value;
let brushSize = parseInt(sizeInput.value, 10);
let erasing = false;

// Начало рисования
canvas.addEventListener('mousedown', (e) => {
    drawing = true;
    ctx.beginPath();
    ctx.moveTo(e.offsetX, e.offsetY);
});

// Рисование
canvas.addEventListener('mousemove', (e) => {
    if (!drawing) return;
    ctx.globalCompositeOperation = erasing ? 'destination-out' : 'source-over';
    ctx.strokeStyle = currentColor;
    ctx.lineWidth = brushSize;
    ctx.lineCap = 'round';
    ctx.lineTo(e.offsetX, e.offsetY);
    ctx.stroke();
});

// Остановка рисования
canvas.addEventListener('mouseup', () => {
    drawing = false;
});

// Обновление цвета кисти
colorPicker.addEventListener('input', () => {
    currentColor = colorPicker.value;
    erasing = false;
});

// Обновление размера кисти
sizeInput.addEventListener('input', () => {
    brushSize = parseInt(sizeInput.value, 10);
});

// Ластик
eraserButton.addEventListener('click', () => {
    erasing = true;
});

// Отправка изображения на сервер
saveButton.addEventListener('click', () => {
    canvas.toBlob(function (blob) {
        const formData = new FormData();
        formData.append('drawing', blob, 'drawing.png');

        fetch(window.location.href, {
            method: 'POST',
            body: formData,
            headers: {
                'X-CSRFToken': getCookie('csrftoken')
            }
        })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'waiting') {
                    alert('Ожидаем других игроков...');
                } else if (data.status === 'ready') {
                    window.location.href = `/game/lobby/${data.game_code}/`;
                }
            })
            .catch(error => {
                console.error('Ошибка при сохранении:', error);
            });
    }, 'image/png');
});

// Получение CSRF-токена для защиты
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
