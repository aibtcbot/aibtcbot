const query = document.querySelector('[data-md-component="search-query"]');

if (query) {
  // Material observes keyup, but IMEs can commit text without a key event.
  const refresh = () => query.dispatchEvent(new Event("keyup"));
  query.addEventListener("compositionend", refresh);
  query.addEventListener("input", event => {
    if (!event.isComposing) refresh();
  });
}
