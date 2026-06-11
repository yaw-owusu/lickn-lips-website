document.addEventListener('DOMContentLoaded',()=>{
  document.querySelectorAll('.carousel').forEach(carousel=>{
    const track=carousel.querySelector('.track');
    const prev=carousel.querySelector('.nav.prev');
    const next=carousel.querySelector('.nav.next');

    const cardWidth = () => track.querySelector('.card').getBoundingClientRect().width + parseInt(getComputedStyle(track).gap || 16);

    prev.addEventListener('click',()=>{
      track.scrollBy({left: -cardWidth(), behavior:'smooth'});
    });
    next.addEventListener('click',()=>{
      track.scrollBy({left: cardWidth(), behavior:'smooth'});
    });

    // drag to scroll
    let isDown=false,startX,scrollLeft;
    track.addEventListener('pointerdown',e=>{
      isDown=true;track.setPointerCapture(e.pointerId);
      startX=e.clientX;scrollLeft=track.scrollLeft;
    });
    track.addEventListener('pointermove',e=>{
      if(!isDown) return; const x=e.clientX; const walk=(startX-x);
      track.scrollLeft = scrollLeft + walk;
    });
    track.addEventListener('pointerup',e=>{isDown=false;});
    track.addEventListener('pointercancel',()=>{isDown=false});
  });
});
