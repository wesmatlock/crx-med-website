document.documentElement.classList.add('js');

const today = document.querySelector('[data-dose-demo]');

if (today) {
  const buttons = [...today.querySelectorAll('button')];
  const count = today.querySelector('[data-dose-count]');
  const { labelMark, labelTaken, count: countText } = today.dataset;

  buttons.forEach((button) => {
    button.addEventListener('click', () => {
      const taken = button.closest('li').classList.toggle('is-taken');
      button.querySelector('[data-dose-label]').textContent = taken ? labelTaken : labelMark;

      const done = today.querySelectorAll('.is-taken').length;
      count.textContent = countText.replace('DONE', done).replace('TOTAL', buttons.length);
    });
  });
}
