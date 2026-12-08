// Exercise desktop wheel easing and its native-input escape paths without a browser.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const source = fs.readFileSync('script.js', 'utf8');
const start = source.indexOf('const reducedMotion =');
const end = source.indexOf("if ('IntersectionObserver' in window", start);
assert(start >= 0 && end > start, 'wheel controller is missing');
const controller = source.slice(start, end);

function setup() {
  const handlers = new Map();
  const documentHandlers = new Map();
  const frames = new Map();
  const classes = new Set();
  const positions = [];
  const body = {};
  const target = { nodeType: 1, parentElement: body, scrollHeight: 0, clientHeight: 0, scrollTop: 0, closest: () => null };
  const reduced = { matches: false, addEventListener() {} };
  const desktop = { matches: true, addEventListener() {} };
  let y = 100;
  let frameId = 0;
  let time = 0;

  const document = {
    body,
    documentElement: {
      scrollHeight: 2000,
      classList: { add: (name) => classes.add(name), remove: (name) => classes.delete(name) },
    },
    addEventListener: (name, handler) => documentHandlers.set(name, handler),
  };
  const window = {
    innerHeight: 600,
    get scrollY() { return y; },
    scrollTo(_x, top) { y = top; positions.push(top); },
    matchMedia: (query) => query.includes('prefers-reduced-motion') ? reduced : desktop,
    getComputedStyle: (node) => ({ overflowY: node.overflowY || 'visible' }),
    addEventListener: (name, handler) => handlers.set(name, handler),
  };
  const requestAnimationFrame = (callback) => { frames.set(++frameId, callback); return frameId; };
  const cancelAnimationFrame = (id) => frames.delete(id);
  vm.runInNewContext(controller, { window, document, requestAnimationFrame, cancelAnimationFrame, Math });

  const wheel = (overrides = {}) => {
    const event = {
      deltaY: 120, deltaX: 0, deltaMode: 0, target,
      defaultPrevented: false, ctrlKey: false, metaKey: false, shiftKey: false,
      preventDefault() { this.defaultPrevented = true; },
      ...overrides,
    };
    handlers.get('wheel')(event);
    return event;
  };
  const flush = () => {
    for (let count = 0; frames.size && count < 200; count++) {
      const [id, callback] = frames.entries().next().value;
      frames.delete(id);
      callback(time += 16);
    }
    assert.equal(frames.size, 0, 'wheel animation did not settle');
  };
  return { wheel, flush, classes, positions, reduced, desktop, handlers, documentHandlers, target, setY: (next) => { y = next; }, getY: () => y, frames };
}

{
  const page = setup();
  assert.equal(page.wheel().defaultPrevented, true, 'coarse wheel step should be smoothed');
  assert(page.classes.has('wheel-smoothing'));
  page.flush();
  assert(Math.abs(page.getY() - 226) < 0.5, 'wheel step should settle at its bounded target');
  assert(!page.classes.has('wheel-smoothing'), 'native CSS scroll behavior should be restored');
  assert(page.positions.every((position, index) => index === 0 || position >= page.positions[index - 1]), 'scroll must move monotonically');
}

{
  const page = setup();
  assert.equal(page.wheel({ deltaY: 15 }).defaultPrevented, false, 'precise trackpad input should remain native');
  assert.equal(page.wheel({ ctrlKey: true }).defaultPrevented, false, 'zoom gesture should remain native');
  assert.equal(page.wheel({ deltaX: 150 }).defaultPrevented, false, 'horizontal gesture should remain native');
  page.reduced.matches = true;
  assert.equal(page.wheel().defaultPrevented, false, 'reduced motion should remain native');
}

{
  const page = setup();
  const nested = { ...page.target, overflowY: 'auto', scrollHeight: 300, clientHeight: 100, scrollTop: 40 };
  assert.equal(page.wheel({ target: nested }).defaultPrevented, false, 'scrollable child should keep its wheel input');
  page.setY(0);
  assert.equal(page.wheel({ deltaY: -120 }).defaultPrevented, false, 'outward top-boundary input should remain native');
}

{
  const page = setup();
  page.wheel();
  page.handlers.get('keydown')({ key: 'PageDown' });
  assert.equal(page.frames.size, 0, 'keyboard input should cancel inertia');
  assert(!page.classes.has('wheel-smoothing'));
}

console.log('Wheel behavior: easing, native escape paths, bounds, and cancellation passed.');
