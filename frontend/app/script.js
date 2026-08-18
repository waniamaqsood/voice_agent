let mediaRecorder;
let audioChunks = [];

startBtn.addEventListener('click', startRecording);

async function startRecording() {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });

    mediaRecorder = new MediaRecorder(stream);

    mediaRecorder.ondataavailable = (event) => {
        audioChunks.push(event.data);
    };
    audioChunks = []
    mediaRecorder.start();
}

async function sendData() {
    const dataBlob = new Blob(audioChunks, { type: 'audio/webm' });

    const formData = new FormData();
    formData.append("file", dataBlob, "recording.webm");

    const response = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData
    });

    const audioBlob = await response.blob();

    const audioUrl = URL.createObjectURL(audioBlob);

    const audioElement = document.querySelector('audio');
    audioElement.src = audioUrl;

}

stopBtn.addEventListener('click', () => {
    mediaRecorder.stop()
    mediaRecorder.onstop = sendData;
});