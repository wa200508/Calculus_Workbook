// These models illustrate E1-002, E1-004 and E1-006. Sliders enforce the input ranges.
export function heater(width, conductance) {
  const rate = conductance / 4
  const equilibrium = 60 / (width * conductance)
  const first = equilibrium * -Math.expm1(-rate * width)
  const peak = first / -Math.expm1(-rate * 10)
  const mean = 6 / conductance

  // Start each pulse with the heat still present after all earlier pulses.
  function rise(seconds) {
    const start = 10 * Math.floor(seconds / 10)
    const elapsed = seconds - start
    const initial = peak * -Math.expm1(-rate * start) * Math.exp(-rate * (10 - width))
    const heating = Math.min(elapsed, width)
    const warmed = initial * Math.exp(-rate * heating) - equilibrium * Math.expm1(-rate * heating)
    return warmed * Math.exp(-rate * (elapsed - heating))
  }
  return { first, peak, mean, rise }
}

export function ripple(frequency) {
  const x = Math.PI * frequency * 0.020
  const gain = angle => Math.sin(angle) / angle
  // A 2 N disturbance has amplitude 2,000 mN.
  return { single: 2000 * Math.abs(gain(2*x)), twice: 2000 * gain(x)**2 }
}

export function fixture(perSupport, percentLeft) {
  const onTie = 20 - 2 * perSupport
  const k = 100 + 10 * perSupport
  const c = 50 + 10 * onTie
  const center = 50 / k
  const difference = 100 * (2 * percentLeft / 100 - 1) / (k + 2*c)
  return { onTie, left: center + difference/2, right: center - difference/2, difference }
}
