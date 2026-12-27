import { T, box, arrow, fig } from './helpers.mjs';

// Chapter 50
export const figures = {
  first_mistake_50: fig(
    720,
    248,
    'One run in five steps. Step 1 misspells the name and finds nothing, and step 2 puts that right: it finds the clause with 90 days. Step 3 looks up what is usual and finds 30 days. This is the first mistake that is never put right. Step 4 takes 30 days off the date, and step 5 answers 1 December. Both of them do their job with the wrong number.',
    'Five steps, and four of them look wrong. Only step 3 needs fixing: step 1 was put right, and steps 4 and 5 were handed the wrong number.',
    `${T(20, 28, 'What the run did', 'small')}
${box(20, 44, 124, 84, 'Step 1|a typo in|the name')}
${arrow('M148 86H158')}
${box(164, 44, 124, 84, 'Step 2|finds the page:|90 days', 'pool')}
${arrow('M292 86H302')}
${box(308, 44, 124, 84, 'Step 3|looks up what’s|usual: 30 days', 'start')}
${arrow('M436 86H446')}
${box(452, 44, 124, 84, 'Step 4|takes 30 days|off the date')}
${arrow('M580 86H590')}
${box(596, 44, 104, 84, 'Step 5|answers|1 December')}
<path class="divide" d="M20 156H700"/>
${T(82, 188, 'put right', 'strong', 'middle')}${T(82, 210, 'at step 2', 'small', 'middle')}
${T(226, 188, 'fine', 'strong', 'middle')}
${T(370, 188, 'the first mistake', 'strong', 'middle')}${T(370, 210, 'write this one down', 'small', 'middle')}
${T(576, 188, 'they follow from it', 'strong', 'middle')}${T(576, 210, 'right sums, wrong number', 'small', 'middle')}`
  ),

  second_mistake_50: fig(
    720,
    262,
    'Of the 100 failed runs, 60 found the page and ignored it. Put that right in all 60, and 27 of them come out right. The other 33 use the right page for the first time and then get the date sum wrong. Before, they had never got as far as that sum with the right number.',
    'Reading couldn’t have shown you the 33. In the runs that you read, that mistake hadn’t happened yet.',
    `${box(20, 74, 176, 104, '60 runs|found the page|and ignored it', 'start')}
${arrow('M200 108L286 62')}${arrow('M200 144L286 196')}
${T(20, 58, 'You fix that, in all 60', 'small')}
${box(292, 24, 200, 76, '27 runs|come out right', 'pool')}
${box(292, 158, 200, 76, '33 runs|get the date sum wrong', 'start')}
${T(512, 58, 'This is what your', 'small')}${T(512, 78, 'fix is worth', 'small')}
${T(512, 192, 'They had never got', 'small')}${T(512, 212, 'that far before', 'small')}`
  ),
};
