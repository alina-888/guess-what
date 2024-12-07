const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
const colorPicker = document.getElementById('color');
const sizeInput = document.getElementById('size');
const eraserButton = document.getElementById('eraser');
const saveButton = document.getElementById('save');
const loadInput = document.getElementById('load');

let drawing = false;
let currentColor = colorPicker.value;
let brushSize = parseInt(sizeInput.value, 10);
let isErasing = false;

// Начало рисования
canvas.addEventListener('mousedown', (e) => {
    drawing = true;
    draw(e.offsetX, e.offsetY, true);
});

canvas.addEventListener('mousemove', (e) => {
    if (!drawing) return;
    draw(e.offsetX, e.offsetY, false);
});

canvas.addEventListener('mouseup', () => {
    drawing = false;
    ctx.beginPath(); // Сброс пути
});

// Обновление цвета
colorPicker.addEventListener('input', () => {
    currentColor = colorPicker.value;
    isErasing = false;
});

// Обновление размера кисти
sizeInput.addEventListener('input', () => {
    brushSize = parseInt(sizeInput.value, 10);
});

// Ластик
eraserButton.addEventListener('click', () => {
    isErasing = true;
});

// Сохранение изображения
saveButton.addEventListener('click', () => {
    const link = document.createElement('a');
    link.download = 'drawing.png';
    link.href = canvas.toDataURL();
    link.click();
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

// Функция рисования
function draw(x, y, start) {
    ctx.fillStyle = isErasing ? '#ffffff' : currentColor;
    ctx.lineWidth = brushSize;
    ctx.lineCap = 'round';

    if (isErasing) {
        ctx.globalCompositeOperation = 'destination-out'; // Стирание
    } else {
        ctx.globalCompositeOperation = 'source-over'; // Обычное рисование
    }

    if (start) {
        ctx.beginPath();
        ctx.arc(x, y, brushSize / 2, 0, Math.PI * 2); // Круглая точка в начале
        ctx.fill();
    } else {
        ctx.lineTo(x, y);
        ctx.stroke();
    }
}
