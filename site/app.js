(() => {
  const grid = document.querySelector('#skill-grid');
  const search = document.querySelector('#skill-search');
  const category = document.querySelector('#category-filter');
  const count = document.querySelector('#result-count');
  const empty = document.querySelector('#empty-state');
  const roleButtons = [...document.querySelectorAll('.role-filter')];
  const reset = document.querySelector('#reset-filter');
  const menuButton = document.querySelector('.menu-toggle');
  const mobileNav = document.querySelector('#mobile-nav');
  let skills = [];
  let selectedRole = 'all';

  const pretty = (value) => String(value || '').replaceAll('-', ' ').replace(/\b\w/g, c => c.toUpperCase());
  const create = (tag, className, text) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  };

  function populateCategories() {
    [...new Set(skills.map(s => s.category).filter(Boolean))].sort().forEach(name => {
      const option = create('option', '', name);
      option.value = name;
      category.append(option);
    });
    document.querySelectorAll('[data-count="skills"]').forEach(node => node.textContent = String(skills.length));
  }

  function makeCard(skill) {
    const card = create('article', 'skill-card');
    const top = create('div', 'skill-card-top');
    top.append(create('span', 'skill-category', skill.category || 'General'));
    top.append(create('span', 'skill-roles', (skill.roles || []).map(pretty).join(' · ')));
    card.append(top);
    card.append(create('h3', '', pretty(skill.name)));
    card.append(create('p', '', skill.description));
    const bottom = create('div', 'skill-card-bottom');
    bottom.append(create('span', 'stage-label', (skill.stage || []).map(pretty).join(' / ') || 'Any stage'));
    const link = create('a', '', 'Open skill ↗');
    link.href = `https://github.com/voyager67/y-combinator-skills/blob/main/skills/${encodeURIComponent(skill.name)}/SKILL.md`;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    bottom.append(link);
    card.append(bottom);
    return card;
  }

  function render() {
    const query = search.value.trim().toLowerCase();
    const categoryValue = category.value;
    const filtered = skills.filter(skill => {
      const matchesCategory = categoryValue === 'all' || skill.category === categoryValue;
      const matchesRole = selectedRole === 'all' || (skill.roles || []).includes(selectedRole);
      const haystack = [skill.name, skill.description, skill.category, ...(skill.roles || []), ...(skill.stage || [])].join(' ').toLowerCase();
      return matchesCategory && matchesRole && (!query || haystack.includes(query));
    });
    grid.replaceChildren(...filtered.map(makeCard));
    grid.setAttribute('aria-busy', 'false');
    count.textContent = `${filtered.length} of ${skills.length} skills`;
    empty.hidden = filtered.length !== 0;
  }

  function resetFilters() {
    search.value = '';
    category.value = 'all';
    selectedRole = 'all';
    roleButtons.forEach(button => {
      const active = button.dataset.role === 'all';
      button.classList.toggle('is-active', active);
      button.setAttribute('aria-pressed', String(active));
    });
    render();
  }

  async function init() {
    try {
      const response = await fetch('data/skills.json', { cache: 'no-cache' });
      if (!response.ok) throw new Error(`Catalogue request failed (${response.status})`);
      const data = await response.json();
      skills = Array.isArray(data.skills) ? data.skills : [];
      populateCategories();
      render();
    } catch (error) {
      grid.setAttribute('aria-busy', 'false');
      grid.replaceChildren(create('p', 'loading-card', 'The catalogue could not be loaded. Browse the complete skill directory on GitHub.'));
      const fallback = create('a', '', 'Open the full skill library ↗');
      fallback.href = 'https://github.com/voyager67/y-combinator-skills/tree/main/skills';
      fallback.target = '_blank';
      fallback.rel = 'noopener noreferrer';
      grid.append(fallback);
      count.textContent = 'Catalogue unavailable';
      console.error(error);
    }
  }

  search.addEventListener('input', render);
  category.addEventListener('change', render);
  reset.addEventListener('click', resetFilters);
  roleButtons.forEach(button => button.addEventListener('click', () => {
    selectedRole = button.dataset.role;
    roleButtons.forEach(other => {
      const active = other === button;
      other.classList.toggle('is-active', active);
      other.setAttribute('aria-pressed', String(active));
    });
    render();
  }));

  document.addEventListener('keydown', event => {
    if (event.key === '/' && !['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement.tagName) && !event.metaKey && !event.ctrlKey && !event.altKey) {
      event.preventDefault();
      search.focus();
    }
    if (event.key === 'Escape' && document.activeElement === search) search.blur();
  });

  menuButton.addEventListener('click', () => {
    const expanded = menuButton.getAttribute('aria-expanded') === 'true';
    menuButton.setAttribute('aria-expanded', String(!expanded));
    menuButton.setAttribute('aria-label', expanded ? 'Open navigation' : 'Close navigation');
    mobileNav.hidden = expanded;
  });
  mobileNav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
    mobileNav.hidden = true;
    menuButton.setAttribute('aria-expanded', 'false');
    menuButton.setAttribute('aria-label', 'Open navigation');
  }));

  const copyButton = document.querySelector('[data-copy]');
  copyButton.addEventListener('click', async () => {
    const original = copyButton.textContent;
    try {
      await navigator.clipboard.writeText(copyButton.dataset.copy);
      copyButton.textContent = 'Copied';
    } catch {
      const area = document.createElement('textarea');
      area.value = copyButton.dataset.copy;
      area.setAttribute('readonly', '');
      area.style.position = 'absolute';
      area.style.left = '-9999px';
      document.body.append(area);
      area.select();
      const copied = document.execCommand('copy');
      area.remove();
      copyButton.textContent = copied ? 'Copied' : 'Copy unavailable';
    }
    window.setTimeout(() => { copyButton.textContent = original; }, 1800);
  });

  init();
})();
