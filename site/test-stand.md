# Explore the test stand

These optional experiments give physical interpretations of E1-001
through E1-006. The calculus problems are self-contained. Each display
uses a mathematical model, so you can compare a prediction with the curve
before changing a control.

<script setup>
import { computed, ref } from 'vue'
import { heater, ripple, fixture } from './.vitepress/theme/stand.js'
import ReadingBar from './.vitepress/theme/ReadingBar.vue'

const width = ref(5)
const conductance = ref(0.40)
const heat = computed(() => heater(width.value, conductance.value))
const curve = computed(() => Array.from({ length: 501 }, (_, i) =>
  (40 + i) + ',' + (200 - 8 * heat.value.rise(i / 10)).toFixed(2)
).join(' '))
const frequency = ref(49)
const error = computed(() => ripple(frequency.value))
const modules = ref(10)
const load = ref(50)
const travel = computed(() => fixture(modules.value, load.value))
</script>

## Heating

The controller supplies 60 J every ten seconds. In E1-002, divide the
conductance by 4 to obtain the exponent coefficient and take the width
in seconds. The resulting integral measures the temperature rise in kelvin.
If you spread those joules over more seconds, what happens to the peak? What happens to the mean?

<div class="instrument">
  <label>Pulse width · {{ width }} s
    <input type="range" min="5" max="10" v-model.number="width" />
  </label>
  <label>Conductance · {{ conductance.toFixed(2) }} W/K
    <input type="range" min="0.36" max="0.44" step="0.01" v-model.number="conductance" />
  </label>
  <svg viewBox="0 0 565 260" role="img" aria-label="Temperature rise over the first five heating cycles from cold. The dashed line marks the 18 kelvin limit.">
    <g fill="currentColor" font-size="20">
      <text x="40" y="21">Temperature rise (K)</text>
      <g v-for="k in [0, 6, 12, 18]" :key="k">
        <text x="30" :y="207 - 8*k" text-anchor="end">{{ k }}</text>
        <path :d="'M40 ' + (200 - 8*k) + 'h500'" stroke="currentColor" :opacity="k === 18 ? 1 : 0.25" :stroke-dasharray="k === 18 ? '7 5' : 'none'" />
      </g>
      <g v-for="tick in [0, 10, 20, 30, 40, 50]" :key="tick">
        <text :x="40 + 10*tick" y="224" text-anchor="middle">{{ tick }}</text>
        <path :d="'M' + (40 + 10*tick) + ' 32v168'" stroke="currentColor" opacity="0.2" />
      </g>
      <text x="290" y="251" text-anchor="middle">Time (s)</text>
    </g>
    <polyline :points="curve" stroke="var(--vp-c-brand-1)" stroke-width="3" fill="none" />
  </svg>
  <p>Dashed line · 18 K limit</p>
  <output>First peak <strong>{{ heat.first.toFixed(3) }} K</strong>. After settling, the mean is <strong>{{ heat.mean.toFixed(3) }} K</strong> and the peak is <strong>{{ heat.peak.toFixed(3) }} K</strong>, {{ heat.peak > 18 ? 'above' : 'within' }} the limit.</output>
</div>

Try the lowest conductance. Compare the last two widths on opposite sides
of the limit. Would rounding to the nearest kelvin change your decision?

[Cold start · E1-001](/problems/e1-001) · [Fixed throughput · E1-002](/problems/e1-002)

## Measurement

Each logger uses the last 40 ms of a force trace. Both report the force at
the midpoint. How much of a 2 N sinusoidal disturbance survives when its
frequency drifts away from 50 Hz?

<div class="instrument">
  <label>Ripple frequency · {{ frequency.toFixed(2) }} Hz
    <input type="range" min="49" max="51" step="0.01" v-model.number="frequency" />
  </label>
  <ReadingBar label="One 40 ms average" :value="error.single" :digits="3" unit="mN" :scale="42" :limit="2" />
  <ReadingBar label="Two 20 ms averages" :value="error.twice" :digits="3" unit="mN" :scale="42" :limit="2" />
  <p>Vertical marks · 2 mN total allowance</p>
  <output>After two stages, approximately <strong>{{ (2 - error.twice).toFixed(3) }} mN</strong> remains for curvature.</output>
</div>

The display shows the maximum error over all phases in millinewtons.
Multiply the absolute error in E1-003 or E1-004 by 1000 for this scale. Compare the
remaining allowance with the curvature bound in E1-004.

[Time stamps · E1-003](/problems/e1-003) · [Two averages · E1-004](/problems/e1-004)

## Motion

In E1-006 the two coordinates are displacements in millimeters.
The fraction on carriage 1 is the parameter $\lambda$. Start with the
100 N load divided equally between the two carriages. With twenty
modules available, adding one per support takes two away from the tie.
Can both carriages move while the relative gauge stays at zero?

<div class="instrument">
  <label>Per support · {{ modules }} &nbsp; On tie · {{ travel.onTie }}
    <input type="range" min="0" max="10" v-model.number="modules" />
  </label>
  <label>Load on carriage 1 · {{ load }} N
    <input type="range" min="0" max="100" v-model.number="load" />
  </label>
  <ReadingBar label="Carriage 1" :value="travel.left" :digits="6" unit="mm" :scale="0.60" :limit="0.415" />
  <ReadingBar label="Carriage 2" :value="travel.right" :digits="6" unit="mm" :scale="0.60" :limit="0.415" />
  <p>Vertical marks · 0.415 mm travel limit</p>
  <output>Relative gauge <strong>{{ travel.difference.toFixed(6) }} mm</strong>. {{ Math.max(travel.left, travel.right) > 0.415 ? 'Travel exceeds the limit' : 'Both carriages meet the limit' }} at this split.</output>
</div>

Move the entire load onto one carriage. Can the same allocation meet the
travel limit for both cases? Compare the size of the margin with the
precision of a gauge reading to the nearest hundredth of a millimeter.

[Relative travel · E1-005](/problems/e1-005) · [Allocating springs · E1-006](/problems/e1-006)

<style scoped>
.instrument {
  padding: 1.2em;
  border: 1px solid var(--vp-c-divider);
  border-radius: 8px;
  background: var(--vp-c-bg-soft);
  font-size: 16px;
  font-variant-numeric: tabular-nums;
  line-height: 1.5;
}
.instrument label { display: block; font-weight: 600; }
.instrument input { display: block; width: 100%; height: 32px; margin-bottom: 12px; accent-color: var(--vp-c-brand-1); cursor: pointer; }
.instrument input:focus-visible { outline: 2px solid var(--vp-c-brand-1); }
.instrument svg { width: 100%; display: block; }
.instrument p { margin: 6px 0 12px; color: var(--vp-c-text-2); font-size: 0.9em; }
.instrument output { display: block; border-top: 1px solid var(--vp-c-divider); padding-top: 0.8em; }
@media (max-width: 480px) {
  .instrument { padding: 0.75em; }
  .instrument svg text { font-size: 24px; }
}
</style>
