document.addEventListener('DOMContentLoaded', function(){
  document.querySelectorAll('.like-btn').forEach(btn => {
    btn.addEventListener('click', async () => {
      const id = btn.dataset.postId;
      const res = await fetch(`/like-toggle/${id}/`, {method:'POST', headers: {'X-CSRFToken': getCookie('csrftoken')}});
      const data = await res.json();
      if(data) btn.querySelector('.likes-count').textContent = data.likes_count;
    });
  });
  const followBtn = document.getElementById('follow-btn');
  if(followBtn){ followBtn.addEventListener('click', async ()=>{ const username=followBtn.dataset.username; const res=await fetch(`/follow-toggle/${username}/`,{method:'POST', headers:{'X-CSRFToken':getCookie('csrftoken')}}); const data=await res.json(); if(data) followBtn.textContent = data.following ? 'Unfollow' : 'Follow'; }); }
  const commentForm = document.getElementById('comment-form');
  if(commentForm){ commentForm.addEventListener('submit', async (e)=>{ e.preventDefault(); const postId = window.location.pathname.split('/').filter(Boolean).pop(); const formData = new FormData(commentForm); const res = await fetch(`/add-comment/${postId}/`,{method:'POST', headers:{'X-CSRFToken':getCookie('csrftoken')}, body: formData}); const data = await res.json(); if(data.ok){ const comments = document.getElementById('comments'); const div = document.createElement('div'); div.innerHTML = `<strong>${data.author}</strong>: ${data.content}`; comments.prepend(div); commentForm.reset(); } }); }
});
function getCookie(name){ let cookieValue = null; if(document.cookie && document.cookie !== ''){ const cookies = document.cookie.split(';'); for(let i=0;i<cookies.length;i++){ const c = cookies[i].trim(); if(c.substring(0, name.length+1) === (name+'=')){ cookieValue = decodeURIComponent(c.substring(name.length+1)); break; } } } return cookieValue; }
