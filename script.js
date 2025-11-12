document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('.btn-increase').forEach(btn => {
    btn.addEventListener('click', function () {
      const id = this.dataset.id;
      const input = document.getElementById('qty_' + id);
      input.value = Math.max(0, (parseInt(input.value || 0) + 1));
    });
  });

  document.querySelectorAll('.btn-decrease').forEach(btn => {
    btn.addEventListener('click', function () {
      const id = this.dataset.id;
      const input = document.getElementById('qty_' + id);
      input.value = Math.max(0, (parseInt(input.value || 0) - 1));
    });
  });
});
