// Shared script for the service, app and case study pages.
// Small on purpose: header state, footer year, and click-to-play videos.
(function () {
  var header = document.getElementById('header');
  if (header) {
    var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 12); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  // A video is a thumbnail linking to YouTube until clicked; then the player
  // replaces it in place. Without JavaScript the link still works.
  document.querySelectorAll('.yt-facade[data-video]').forEach(function (link) {
    link.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      var holder = document.createElement('div');
      holder.className = link.className;
      var frame = document.createElement('iframe');
      frame.src = 'https://www.youtube-nocookie.com/embed/' +
        encodeURIComponent(link.dataset.video) + '?autoplay=1&rel=0';
      frame.title = link.getAttribute('aria-label') || 'Video';
      frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      frame.allowFullscreen = true;
      holder.appendChild(frame);
      link.replaceWith(holder);
    });
  });
})();
