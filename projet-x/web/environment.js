(function (root, factory) {
  const api = factory();
  if (root) root.ExplorationEnvironment = api;
  if (typeof module === 'object' && module.exports) module.exports = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  const WEATHER = Object.freeze(['clear', 'rain', 'fog', 'snow', 'storm']);

  function getDayCycle(elapsedSeconds, cycleDuration = 720) {
    if (!Number.isFinite(elapsedSeconds) || elapsedSeconds < 0 || !Number.isFinite(cycleDuration) || cycleDuration <= 0) {
      throw new RangeError('Day cycle values must be finite and positive.');
    }
    const progress = (elapsedSeconds % cycleDuration) / cycleDuration;
    const angle = progress * Math.PI * 2 - Math.PI / 2;
    const daylight = Math.max(0, Math.sin(angle));
    const hour = Math.floor(progress * 24);
    const minute = Math.floor((progress * 24 - hour) * 60);
    const period = daylight > 0.72 ? 'jour' : daylight > 0.12 ? 'aube / crépuscule' : 'nuit';
    return { progress, daylight, hour, minute, period };
  }

  function getWeather(elapsedSeconds, segmentDuration = 180, sequence = WEATHER) {
    if (!Number.isFinite(elapsedSeconds) || elapsedSeconds < 0 || !Number.isFinite(segmentDuration) || segmentDuration <= 0 || !Array.isArray(sequence) || sequence.length === 0) {
      throw new RangeError('Weather cycle values are invalid.');
    }
    const index = Math.floor(elapsedSeconds / segmentDuration) % sequence.length;
    const type = sequence[index];
    if (!WEATHER.includes(type)) throw new RangeError('Unknown weather type: ' + type);
    return { type, index, progress: (elapsedSeconds % segmentDuration) / segmentDuration };
  }

  return Object.freeze({ WEATHER, getDayCycle, getWeather });
});
