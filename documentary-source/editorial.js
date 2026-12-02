const editorial = [
  {
    time: '6:15 a.m.', title: 'The Empty Bucket', route: 'river',
    description: 'An ordinary morning begins with a nearly empty container.',
    feature: 'collection', featureAfter: 'Water Before Everything Else',
    comparison: 'Three ways to get water this morning',
    options: [
      ['Collect from the nearby river', 'Close and free to use', 'The household still faces uncertainty about safety.'],
      ['Travel to the improved water source', 'Amina seeks a source more likely to be safe', 'The trip takes longer and costs money.'],
      ['Ask Mama Sade for some water', 'A neighbor can share a little', 'The supply is temporary, and both households need water.'],
    ],
  },
  {
    time: 'Late morning', title: 'The Cost of a Choice', route: 'share',
    description: 'The cost of water shows up in the rest of the day.',
    feature: 'household', featureAfter: 'The Morning Continues',
    comparison: 'What can wait when water is running low?',
    options: [
      ['Help with the food business', 'Customers and income get attention', 'The water container keeps getting lower.'],
      ['Spend more time collecting water', 'The immediate water need takes priority', 'Work, errands, and rest have to wait.'],
      ['Divide responsibilities with her mother', 'The family can share the work', 'They still need a reliable water source.'],
    ],
  },
  {
    time: 'Several weeks later', title: 'The Borehole That Stopped Working', route: 'meeting',
    description: 'A repair changes daily life, then the pump stops again.',
    feature: 'pump', featureAfter: 'Finally, Some Good News',
    comparison: 'What can residents do when the borehole fails?',
    options: [
      ['Contact the repair organization and wait', 'The original repair team may know the system', 'The village has no clear response timeline.'],
      ['Suggest household contributions', 'Residents may be able to pool funds', 'Households have different means, and the fault and cost are still unknown.'],
      ['Organize a community meeting', 'Residents can ask who maintains the pump and seek advice', 'Repair may still require outside funding and expertise.'],
    ],
  },
  {
    time: 'Two weeks after the breakdown', title: 'Who Gets a Say?', route: 'consult',
    description: 'At a village meeting, a convenient site raises a bigger question.',
    feature: 'community', featureAfter: 'The Community Meeting',
    comparison: 'What could Amina bring to the meeting?',
    options: [
      ['Support the market location', 'The market is familiar and easy for some to reach', 'Households beyond the farms may face a longer trip.'],
      ['Ask who was consulted', 'The discussion includes more households’ needs', 'One meeting cannot reach everybody.'],
      ['Ask who will maintain the facility', 'The group discusses a committee, funds, and a technician', 'Responsibilities still need clear commitments.'],
    ],
  },
  {
    time: 'Two years later', title: 'Beyond the First Drop', route: 'accountability',
    description: 'A new water point faces a familiar test.',
    feature: 'facility', featureAfter: 'Something Finally Changed',
    comparison: 'What helps a water system respond when something goes wrong?',
    options: [
      ['Ask for regular maintenance updates', 'Residents can see who is responding and what is happening', 'Someone still needs to keep the information current.'],
      ['Invite more residents to report concerns', 'The committee hears from people who use the facility differently', 'Feedback needs to reach people who cannot attend meetings.'],
      ['Ask how future repairs will be funded', 'Maintenance commitments are discussed before a crisis', 'A reliable funding arrangement still has to be worked out.'],
    ],
  },
];
const chronology = [
  ['6:15 a.m.', 'The household runs low on water.', 1],
  ['Late morning', 'Water collection competes with work and other responsibilities.', 2],
  ['Over the following weeks', 'The old borehole is repaired, then fails again.', 3],
  ['Two weeks after the failure', 'Residents discuss where and how to improve access.', 4],
  ['Two years later', 'The new facility faces a temporary closure and reopens after the issue is addressed.', 5],
];
