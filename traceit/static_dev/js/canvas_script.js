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

const updateEraserButton = () => {
  color = erasing ? "red" : "white"
    document.getElementById("eraser").style = 'background:' + color;
}
const getCsrfFromCookies = async () => (await window.cookieStore.get("csrftoken")).value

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
  updateEraserButton()
});

// Обновление цвета кисти
colorPicker.addEventListener("input", () => {
  currentColor = colorPicker.value;
  erasing = false;
  updateEraserButton()
});

colorPicker.addEventListener("click", () => {
  erasing = false;
  updateEraserButton()
});


// Обновление размера кисти
sizeInput.addEventListener("input", () => {
  brushSize = parseInt(sizeInput.value, 10);
});

// Ластик
eraserButton.addEventListener("click", () => {
  erasing = !erasing;
  updateEraserButton()
});

// Загрузка изображения первого пользователя в режиме D2
if (gameStatus === "D2") {
  var img = new Image();
    img.onload = () => {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
    };
    img.src = drawing1_url;
}


// Отправка изображения на сервер
saveButton.addEventListener("click", () => {
  canvas.toBlob( async function (blob) {
    const formData = new FormData();
    formData.append("drawing", blob, "drawing.png");
    fetch(window.location.href, {
      method: "POST",
      body: formData,
      headers: {
        "X-CSRFToken": await getCsrfFromCookies(),
      },
    })
      .then((response) => response.json())
      .then((data) => {
        if (data.data === "ok") {
          window.location.href = '/game/' + gameCode;
        }
      })
      .catch((error) => {
        console.error("Ошибка при сохранении:", error);
      });
  }, "image/png");
});