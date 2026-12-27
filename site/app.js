const filters = document.querySelector('nav');
const links = [...filters.querySelectorAll('a')];
const projects = [...document.querySelectorAll('article')];
const heading = document.title;
const theme = document.querySelector('#theme');
const system = matchMedia('(prefers-color-scheme: light)');

function applyFilter() {
  const current = links.find((link) => link.hash === location.hash) ?? links[0];
  const tag = current.hash.slice(1);
  let visible = 0;
  for (const link of links) {
    if (link === current) link.setAttribute('aria-current', 'true');
    else link.removeAttribute('aria-current');
  }
  for (const card of projects) {
    card.hidden = !card.dataset.tags.split(' ').includes(tag);
    if (!card.hidden) visible++;
  }
  document.querySelector('.grid').dataset.count = String(visible);
  document.querySelector('#notice').hidden = tag !== 'windows';
  document.querySelector('#result').textContent = `Показано проектов: ${visible} из ${projects.length}`;
  document.title = tag === 'all' ? heading : `${current.firstChild.data} · ${heading}`;
}

function setTheme(light) {
  document.documentElement.dataset.theme = light ? 'light' : 'dark';
  document.querySelector('meta[name=theme-color]').content = getComputedStyle(document.documentElement).getPropertyValue('--page').trim();
  const label = light ? 'Включить тёмную тему' : 'Включить светлую тему';
  theme.title = label;
  theme.setAttribute('aria-label', label);
  theme.querySelector('use').setAttribute('href', light ? '#moon' : '#sun');
}

// Тема действует до перезагрузки страницы. Настройки на диск не записываются.
const followSystem = () => setTheme(system.matches);
system.addEventListener('change', followSystem);
theme.addEventListener('click', () => {
  system.removeEventListener('change', followSystem);
  setTheme(document.documentElement.dataset.theme !== 'light');
});
followSystem();
theme.hidden = false;
document.querySelector('.skip').addEventListener('click', (event) => {
  event.preventDefault();
  document.querySelector('main').focus();
});
addEventListener('hashchange', applyFilter);
applyFilter();
filters.hidden = false;
