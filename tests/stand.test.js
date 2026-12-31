import assert from 'node:assert/strict'
import test from 'node:test'
import { fixture, heater, ripple } from '../site/.vitepress/theme/stand.js'

function near(actual, expected, tolerance = 1e-10) {
  assert.ok(Math.abs(actual - expected) <= tolerance, `${actual} differs from ${expected}`)
}

test('E1-001/002 — the trace carries heat across switches and approaches the reported peak', () => {
  for (const conductance of [0.36, 0.4, 0.44]) {
    for (let width = 5; width <= 10; width++) {
      const model = heater(width, conductance)
      near(model.rise(0), 0)
      near(model.rise(width), model.first)
      near(model.rise(10), model.first * Math.exp(-(10-width) * conductance / 4))
      near(model.rise(400 + width), model.peak)
      near(model.mean * 10 * conductance, 60)
    }
  }
  near(heater(5, 0.4).peak, 18.673780, 1e-6)
  near(heater(8, 0.36).peak, 18.018393, 1e-6)
  near(heater(9, 0.36).peak, 17.323695, 1e-6)
})

test('E1-003/004 — ripple in mN vanishes at nominal frequency and obeys the two-stage bound', () => {
  near(ripple(50).single, 0)
  near(ripple(50).twice, 0)
  near(ripple(49).single, 40.708987, 1e-6)
  for (let i = 4900; i <= 5100; i++) {
    const { twice } = ripple(i / 100)
    assert.ok(twice >= 0 && twice < 0.834)
  }
})

test('E1-005/006 — both force balances hold at every selectable load and allocation', () => {
  for (let modules = 0; modules <= 10; modules++) {
    for (let load = 0; load <= 100; load++) {
      const { onTie, left, right, difference } = fixture(modules, load)
      assert.equal(2 * modules + onTie, 20)
      const k = 100 + 10 * modules
      const c = 50 + 10 * onTie
      near(left - right, difference)
      near(k * left + c * difference, load)
      near(k * right - c * difference, 100 - load)
    }
  }
})
