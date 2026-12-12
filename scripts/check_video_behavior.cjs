// Exercise automatic showcase playback rules without a browser or runtime packages.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const source = fs.readFileSync('script.js', 'utf8');
const marker = 'const autoVideos =';
assert(source.includes(marker), 'automatic video controller is missing');
const controller = source.slice(source.indexOf(marker));

let observer;
class FakeObserver {
  constructor(callback) { this.callback = callback; observer = this; }
  observe() {}
  update(video, ratio) {
    this.callback([{ target: video, isIntersecting: ratio > 0, intersectionRatio: ratio }]);
  }
}

class FakeVideo {
  constructor(delayed = false) {
    this.delayed = delayed;
    this.paused = true;
    this.events = {};
    this.plays = 0;
    this.pauses = 0;
  }
  addEventListener(type, callback) { this.events[type] = callback; }
  play() {
    this.plays++;
    if (!this.delayed) this.startPending();
    return Promise.resolve();
  }
  startPending() {
    this.paused = false;
    this.events.play();
  }
  pause() {
    this.paused = true;
    this.pauses++;
    this.events.pause();
  }
}

const videos = [new FakeVideo(), new FakeVideo(), new FakeVideo(true)];
const reducedMotion = {
  matches: false,
  addEventListener(_type, callback) { this.change = callback; },
};
vm.runInNewContext(controller, {
  document: { querySelectorAll: () => videos, querySelector: () => null },
  window: { IntersectionObserver: FakeObserver },
  IntersectionObserver: FakeObserver,
  reducedMotion,
  WeakMap,
});

const clip = videos[0];
observer.update(clip, 0.2);
assert.equal(clip.plays, 0, 'wait until substantially visible');
observer.update(clip, 0.6);
assert.equal(clip.plays, 1, 'start muted showcase clip in view');
observer.update(clip, 0.1);
assert.equal(clip.pauses, 1, 'pause offscreen clip');
observer.update(clip, 0.6);
assert.equal(clip.plays, 2, 'resume automatic playback on reentry');
clip.pause();
observer.update(clip, 0.1);
observer.update(clip, 0.6);
assert.equal(clip.plays, 2, 'respect manual pause');
clip.play();
observer.update(clip, 0.1);
assert.equal(clip.pauses, 3, 'stop manual playback offscreen');
observer.update(clip, 0.6);
assert.equal(clip.plays, 3, 'do not automatically resume manually started clip');

const other = videos[1];
reducedMotion.matches = true;
observer.update(other, 0.6);
assert.equal(other.plays, 0, 'reduced motion suppresses autoplay');
reducedMotion.matches = false;
reducedMotion.change({ matches: false });
assert.equal(other.plays, 1, 'autoplay may resume after reduced motion is disabled');
reducedMotion.matches = true;
reducedMotion.change({ matches: true });
assert.equal(other.pauses, 1, 'turning on reduced motion pauses automatic playback');

const delayed = videos[2];
reducedMotion.matches = false;
observer.update(delayed, 0.6);
observer.update(delayed, 0.1);
delayed.startPending();
assert.equal(delayed.paused, true, 'delayed playback cannot start offscreen');

console.log('Video behavior: visibility, manual pause, reduced motion, and delayed start passed.');
