// Locally synthesised wind and two short bird calls. Never start without a gesture.
export function ambience() {
  let audio, master, timer
  let enabled = false
  function setup() {
    audio = new AudioContext()
    master = audio.createGain()
    master.gain.value = 0
    master.connect(audio.destination)
    const noise = audio.createBuffer(1, audio.sampleRate * 5, audio.sampleRate)
    const data = noise.getChannelData(0)
    for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1
    const breeze = audio.createBufferSource()
    breeze.buffer = noise
    breeze.loop = true
    const filter = audio.createBiquadFilter()
    filter.type = 'lowpass'
    filter.frequency.value = 620
    const flutter = audio.createOscillator()
    const amp = audio.createGain()
    flutter.frequency.value = 0.085
    amp.gain.value = 195
    flutter.connect(amp).connect(filter.frequency)
    breeze.connect(filter).connect(master)
    flutter.start()
    breeze.start()
  }
  function song() {
    const start = audio.currentTime + 0.14
    const pitch = 1720 + Math.random() * 440
    for (const [offset, f, end] of [
      [0, 1, 1.31],
      [0.22, 1.17, 0.89],
      [0.35, 1.01, 1.12],
    ]) {
      const oscillator = audio.createOscillator()
      const gain = audio.createGain()
      const t = start + offset
      oscillator.frequency.setValueAtTime(pitch * f, t)
      oscillator.frequency.exponentialRampToValueAtTime(pitch * end, t + 0.12)
      gain.gain.setValueAtTime(0, t)
      gain.gain.linearRampToValueAtTime(0.089, t + 0.039)
      gain.gain.exponentialRampToValueAtTime(0.0001, t + 0.16)
      oscillator.connect(gain).connect(master)
      oscillator.start(t)
      oscillator.stop(t + 0.18)
    }
    timer = setTimeout(song, 4300 + Math.random() * 9100)
  }
  async function refresh() {
    clearTimeout(timer)
    if (enabled && !document.hidden) {
      await audio.resume()
      master.gain.setTargetAtTime(0.19, audio.currentTime, 0.2)
      song()
    } else if (audio) {
      master.gain.setTargetAtTime(0, audio.currentTime, 0.025)
      timer = setTimeout(() => audio.suspend(), 180)
    }
  }
  document.addEventListener('visibilitychange', refresh)
  return async () => {
    if (!audio) setup()
    enabled = !enabled
    await refresh()
    return enabled
  }
}
