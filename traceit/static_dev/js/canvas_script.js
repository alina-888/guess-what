const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
const colorPicker = document.getElementById("color");
const sizeInput = document.getElementById("size");
const eraserButton = document.getElementById("eraser");
const saveButton = document.getElementById("save");
const gameCode = window.location.href.split("/drawing/")[1];

let drawing = false;
let currentColor = colorPicker.value;
let brushSize = parseInt(sizeInput.value, 10);
let erasing = false;
let lastX = 0;
let lastY = 0;

// Начало рисования
canvas.addEventListener("mousedown", (e) => {
  drawing = true;
  lastX = e.offsetX;
  lastY = e.offsetY;
  ctx.beginPath();
  ctx.moveTo(lastX, lastY);
});

// Рисование
canvas.addEventListener("mousemove", (e) => {
  if (!drawing) return;

  const x = e.offsetX;
  const y = e.offsetY;

  ctx.globalCompositeOperation = erasing ? "destination-out" : "source-over";
  ctx.lineWidth = brushSize;
  ctx.lineCap = "round";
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
canvas.addEventListener("mouseup", () => {
  drawing = false;
});

// Обновление цвета кисти
colorPicker.addEventListener("input", () => {
  currentColor = colorPicker.value;
  erasing = false;
});

// Обновление размера кисти
sizeInput.addEventListener("input", () => {
  brushSize = parseInt(sizeInput.value, 10);
});

// Ластик
eraserButton.addEventListener("click", () => {
  erasing = true;
});

// Загрузка изображения первого пользователя в режиме D2
const gameStatus = "{{ game.status }}"; // Передаётся из шаблона
if (gameStatus === "D2") {
    const drawing1Url = "{{ game.drawing1 }}"; // Передаётся из шаблона
    const backgroundImage = new Image();
    backgroundImage.src = drawing1Url;

    backgroundImage.onload = () => {
        ctx.drawImage(backgroundImage, 0, 0, canvas.width, canvas.height);
    };

    backgroundImage.onerror = () => {
        console.error("Failed to load drawing1 from the database.");
    };
}


// Отправка изображения на сервер
saveButton.addEventListener("click", () => {
  canvas.toBlob(function (blob) {
    const formData = new FormData();
    formData.append("drawing", blob, "drawing.png");

    fetch(window.location.href, {
      method: "POST",
      body: formData,
      headers: {
        "X-CSRFToken": getCookie("csrftoken"),
      },
    })
      .then((response) => response.json())
      .then((data) => {
        if (data.data === "ok") {
          window.location.href = '/game/lobby/' + gameCode;
        }
      })
      .catch((error) => {
        console.error("Ошибка при сохранении:", error);
      });
  }, "image/png");
});

// Получение CSRF-токена для защиты
function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== "") {
    const cookies = document.cookie.split(";");
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim();
      if (cookie.substring(0, name.length + 1) === name + "=") {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
}
const csrftoken = getCookie('csrftoken');
