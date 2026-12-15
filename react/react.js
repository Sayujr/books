(function () {
  var REACT_URL = 'https://us-central1-mirage-challenges.cloudfunctions.net/react';
  var q = new URLSearchParams(location.search);
  var api = q.get('api'); // testing override only
  if (api && /^https?:\/\/(localhost|127\.0\.0\.1)(:\d+)?\//.test(api)) REACT_URL = api;
  var b = q.get('b') || '', r = q.get('r') || '', t = q.get('t') || 'this book', a = q.get('a') || '';
  var c = q.get('c') || '', isbn = q.get('i') || '';
  var REVIEWS = 'https://wanderingmirages.wordpress.com/category/books/book-reviews/';
  var PICKER = 'https://books.wanderingmirages.com/picker/';
  var add = 'https://challenges.wanderingmirages.com/?add=1&title=' + encodeURIComponent(t) +
    '&author=' + encodeURIComponent(a) + '&isbn=' + encodeURIComponent(isbn);
  var $ = function (id) { return document.getElementById(id); };

  function btn(href, label, cls) {
    var el = document.createElement('a');
    el.className = 'btn ' + cls; el.href = href; el.textContent = label;
    $('btns').appendChild(el);
  }
  function title(pre, post) {
    var h = $('head'); h.textContent = '';
    h.appendChild(document.createTextNode(pre));
    var em = document.createElement('em'); em.textContent = t; h.appendChild(em);
    h.appendChild(document.createTextNode(post));
  }
  function say(id, s) { var el = $(id); el.textContent = s; el.hidden = false; }
  if (/^https:\/\//.test(c)) { var im = $('cover'); im.src = c; im.hidden = false; im.onerror = function () { im.hidden = true; }; }

  var call = null;
  if (/^[a-z0-9-]{1,80}$/.test(b) && /^(loved|notforme|want)$/.test(r)) {
    call = fetch(REACT_URL + '?b=' + encodeURIComponent(b) + '&r=' + r)
      .then(function (x) { if (!x.ok) throw 0; return x.json(); }).catch(function () { return null; });
  }

  if (r === 'want') {
    title('Adding ', ' to your challenge.');
    var go = function () { location.replace(add); };
    if (call) Promise.race([call, new Promise(function (ok) { setTimeout(ok, 2500); })]).then(go); else go();
    btn(add, 'Continue', 'red');
  } else if (r === 'notforme') {
    $('head').textContent = 'Thanks for telling me.';
    say('sub', 'Not every book suits every reader.');
    btn(PICKER, 'Find a book that suits you better', 'red');
  } else {
    title('Thanks. You loved ', '.');
    btn(add, 'Add it to my challenge', 'red');
    btn(REVIEWS, 'Read more reviews', 'line');
    if (call) call.then(function (d) {
      if (d && d.loved >= 5) say('sub', d.loved + ' readers loved it so far.');
    });
  }
})();
