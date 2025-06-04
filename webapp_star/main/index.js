async function setupWebcam() {
  const webcamElement = document.getElementById('webcam');
  const stream = await navigator.mediaDevices.getUserMedia({ video: true });

  console.log(stream);

  webcamElement.srcObject = stream;
  return new Promise((resolve) => {
      webcamElement.onloadedmetadata = () => {
          resolve(webcamElement);
      };
  });
}
async function run() {
  const webcamElement = await setupWebcam();
  const model = await tf.loadGraphModel("./tfjs/model.json");
  const canvas = document.getElementById('canvas');
  const ctx = canvas.getContext('2d');
  async function detect() {
    const img = tf.browser.fromPixels(webcamElement)
    tf.image.cropAndResize(img.expandDims(), tf.tensor2d([]), [0], [640, 640]);
    const resizedimg = tf.transpose(img, [0, 1, 2, 3]) // 形状を変更

      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(webcamElement, 0, 0, canvas.width, canvas.height);

      // 予測結果の処理
      predictions.forEach(prediction => {
          // 予測結果に応じたバウンディングボックスとラベルの描画
          const boundingBox = prediction.arraySync();
          const [x, y, width, height] = boundingBox;
          const text = prediction.class;

          // バウンディングボックス
          ctx.strokeStyle = "#FF0000";
          ctx.lineWidth = 4;
          ctx.strokeRect(x, y, width, height);

          // ラベルとスコア
          ctx.fillStyle = "#FF0000";
          ctx.font = "18px Arial";
          ctx.fillText(text, x, y);
      });


      requestAnimationFrame(detect);
  }
  detect();
}
run();
