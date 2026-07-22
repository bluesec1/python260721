// 간단한 상호작용: 이메일 버튼 클릭 시 콘솔 로그와 토스트 표시
document.addEventListener('DOMContentLoaded', () => {
  const emailBtn = document.getElementById('emailBtn');
  emailBtn.addEventListener('click', () => {
    console.log('Email button clicked: bluesec@gmail.com');
    showToast('이메일 창이 열립니다.');
  });
});

function showToast(message){
  const t = document.createElement('div');
  t.textContent = message;
  t.style.position = 'fixed';
  t.style.right = '18px';
  t.style.bottom = '18px';
  t.style.padding = '8px 12px';
  t.style.background = 'rgba(0,0,0,0.75)';
  t.style.color = '#fff';
  t.style.borderRadius = '8px';
  t.style.zIndex = 9999;
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 2600);
}