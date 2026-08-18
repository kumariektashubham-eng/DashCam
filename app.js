document.addEventListener('DOMContentLoaded', () => {
  const rollNoInput = document.getElementById('rollNoInput');
  const applyBtn = document.getElementById('applyBtn');
  const frontRtmpUrl = document.getElementById('frontRtmpUrl');
  const backRtmpUrl = document.getElementById('backRtmpUrl');
  const flvFrontUrl = document.getElementById('flvFrontUrl');
  const viewerFrame = document.getElementById('viewerFrame');
  const externalViewerBtn = document.getElementById('externalViewerBtn');

  // Load saved roll number from localStorage
  const savedRollNo = localStorage.getItem('pocket_dashcam_web_rollno') || '22BCS0421';
  rollNoInput.value = savedRollNo;
  updateEndpoints(savedRollNo);

  applyBtn.addEventListener('click', () => {
    const rawVal = rollNoInput.value.trim().toUpperCase();
    if (!rawVal) {
      alert('Please enter a valid Roll Number!');
      return;
    }
    localStorage.setItem('pocket_dashcam_web_rollno', rawVal);
    updateEndpoints(rawVal);
  });

  function updateEndpoints(rollNo) {
    const frontUrl = `rtmp://15.207.177.194:1936/hackathon/${rollNo}_front`;
    const backUrl = `rtmp://15.207.177.194:1936/hackathon/${rollNo}_back`;
    const flvUrl = `http://15.207.177.194:8081/hackathon/${rollNo}_front.flv`;
    const playerUrl = `http://15.207.177.194:8081/web/player.html`;

    frontRtmpUrl.textContent = frontUrl;
    backRtmpUrl.textContent = backUrl;
    flvFrontUrl.textContent = flvUrl;

    viewerFrame.src = playerUrl;
    externalViewerBtn.href = playerUrl;
  }
});

function copyText(elementId) {
  const text = document.getElementById(elementId).textContent;
  navigator.clipboard.writeText(text).then(() => {
    alert(`Copied: ${text}`);
  });
}
