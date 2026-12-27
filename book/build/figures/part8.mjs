import { T, box, arrow, fig } from './helpers.mjs';

export const part8Figures = {
  lora_matrices: fig(
    720,
    290,
    'An input vector enters two parallel paths. On the left, a large 4096 by 4096 frozen base weight matrix in teal stays unchanged. On the right, two thin orange matrices of rank 8, 4096 by 8 and 8 by 4096, are trained and added to the output.',
    'LoRA leaves the 16.8 million frozen weights alone and trains two thin rank-8 matrices beside them.',
    `${box(20, 114, 108, 60, 'Input x|4,096')}
${arrow('M128 134C162 134 168 78 214 78')}${arrow('M128 154C162 154 168 210 214 210')}
${box(220, 38, 224, 80, 'Frozen W|4,096 × 4,096 = 16.8M', 'pool')}
${box(220, 174, 102, 72, 'A (train)|4,096 × 8', 'start')}${arrow('M322 210H348')}${box(352, 174, 102, 72, 'B (starts 0)|8 × 4,096', 'start')}
${arrow('M444 78C486 78 492 126 520 126')}${arrow('M454 210C486 210 492 162 520 162', 'thick')}
${box(524, 114, 52, 60, '+|add')}${arrow('M576 144H602')}${box(606, 114, 94, 60, 'Output|4,096')}
${T(336, 274, '65,536 adapter weights (0.4% of W) do all the learning', 'small', 'middle')}`,
  ),
  distill_router: fig(
    720,
    330,
    'Two halves. On top, an offline distillation path sends training inputs to a large teacher model, filters outputs with a verifier, and trains a small student model on verified pairs. Below, an online router sends requests to the small model first and escalates only uncertain ones to the large model.',
    'Train the small model offline on verified teacher outputs, then pass up only the hard jobs online.',
    `${T(20, 26, 'Offline: distil with a verifier', 'strong')}
${box(20, 42, 128, 60, 'Inputs|from prod logs')}${arrow('M148 72H184')}
${box(188, 42, 148, 60, 'Teacher|2¢ a job', 'start')}${arrow('M336 72H372')}
${box(376, 42, 140, 60, 'Verifier|drops bad runs', 'pool')}${arrow('M516 72H552')}
${box(556, 42, 144, 60, 'Small student|0.1¢ a job', 'pool')}
<path class="divide" d="M20 132H700"/>
${T(20, 162, 'Online: cascade in production', 'strong')}
${box(20, 198, 124, 60, '1M jobs|every month')}${arrow('M144 228H182')}
${box(186, 198, 152, 60, 'Small model|0.1¢ each', 'pool')}
${arrow('M338 214C374 214 384 186 432 186')}${arrow('M338 242C374 242 384 270 432 270', 'thick')}
${box(436, 154, 264, 58, '90% confident -> return|$1,000 for 900,000 jobs', 'pool')}
${box(436, 238, 264, 64, '10% uncertain -> escalate|big model adds $2,000', 'start')}`,
  ),
};
