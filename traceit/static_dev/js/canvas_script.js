// Настройки
const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
const colorPicker = document.getElementById('color');
const sizeInput = document.getElementById('size');
const eraserButton = document.getElementById('eraser');
const saveButton = document.getElementById('save');
const loadInput = document.getElementById('load');
const gameCode = window.location.href.split("/drawing/")[1];

let drawing = false;
let currentColor = colorPicker.value;
let brushSize = parseInt(sizeInput.value, 10);
let erasing = false;
let lastX = 0;
let lastY = 0;

// Функция начала рисования
canvas.addEventListener('mousedown', (e) => {
    drawing = true;
    lastX = e.offsetX;
    lastY = e.offsetY;
    ctx.beginPath();
    ctx.moveTo(lastX, lastY);
});

// Функция рисования
canvas.addEventListener('mousemove', (e) => {
    if (!drawing) return;

    const x = e.offsetX;
    const y = e.offsetY;

    ctx.globalCompositeOperation = erasing ? 'destination-out' : 'source-over';
    ctx.lineWidth = brushSize;
    ctx.lineCap = 'round';
    ctx.strokeStyle = currentColor;

    // Сглаживание линий
    ctx.beginPath();
    ctx.moveTo(lastX, lastY);
    ctx.lineTo(x, y);
    ctx.stroke();

    ctx.beginPath();
    ctx.arc(x, y, brushSize / 2, 0, Math.PI * 2);
    ctx.fillStyle = currentColor;
    ctx.fill();

    lastX = x;
    lastY = y;
});

// Остановка рисования
canvas.addEventListener('mouseup', () => {
    drawing = false;
    ctx.closePath();
});

// Остановка рисования при выходе мыши
canvas.addEventListener('mouseout', () => {
    drawing = false;
    ctx.closePath();
});

// Обновление цвета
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

// Сохранение изображения
saveButton.addEventListener('click', () => {
canvas.toBlob(function(blob) {
        // Create a FormData object
        const formData = new FormData();
        formData.append('drawing', blob, 'drawing.png');

        // Send the request to the server
        fetch(window.location.href, {
            method: 'POST',
            body: formData,
            headers: {
                'X-CSRFToken': getCookie('csrftoken')  // Important for Django CSRF protection
            }
        })
        .then(response => {
            if (response.ok) {
                // Redirect or handle successful save
                window.location.href = '/game/lobby/' + gameCode;
            } else {
                // Handle errors
                console.error('Save failed');
            }
        })
        .catch(error => {
            console.error('Error:', error);
        });
    }, 'image/png');
});


// Загрузка изображения
loadInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const img = new Image();
    const reader = new FileReader();
    reader.onload = (event) => {
        img.onload = () => {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        };
        img.src = event.target.result;
    };
    reader.readAsDataURL(file);
});

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            // Does this cookie string begin with the name we want?
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
const csrftoken = getCookie('csrftoken');
