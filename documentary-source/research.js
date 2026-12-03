const cards = [
  [
    "Why might someone use water that could be unsafe?",
    "In a study of Tinda Village in northeastern Nigeria, Wada and colleagues documented dependence on sources including a river, dam, and unsanitary well. In a separate study, Beshiru and colleagues investigated water quality in five rivers in Edo North and reported serious quality concerns. These studies do not describe Amina or her fictional village, but they show why finding water and finding safe water are different problems."
  ],
  [
    "When is a water source truly accessible?",
    "Aikowe and Mazancová surveyed 404 respondents and interviewed 12 participants in Kogi State, examining factors that influence water-source choices. Their findings show that source choice varies with local and household characteristics; not every factor they tested was statistically significant. Amina's fictional day illustrates how time, travel, and cost can make a source difficult to use regularly."
  ],
  [
    "What happens after a water facility is built?",
    "In a survey of selected rural riverine communities in Nigeria's Niger Delta, Ordinioha examined 374 community water facilities and found 89 functional at the time of the study (23.8%). The remaining 285 were nonfunctional. This is a finding about the facilities in that study, not a national failure rate. Amina's repeated borehole breakdown is fictional."
  ],
  [
    "Whose knowledge matters in water planning?",
    "Research on Nigeria's water challenges discusses the need for effective infrastructure and coordinated management. People who use water facilities also know which routes, costs, schedules, and locations affect their households. Amina's meeting is an imagined example of how community knowledge and technical expertise could inform planning together."
  ],
  [
    "What makes water access last?",
    "Studies of Nigeria's water challenges show why having infrastructure is not enough: water quality and continued functionality also matter. Ordinioha's study found many facilities nonfunctional at the time of assessment. Àlàáfíà's improved system two years later is a fictional possibility, not evidence that any specific intervention succeeded."
  ]
];
const references = {
  aikowe: {short: 'Aikowe and Mazancová (2021)', author: 'Aikowe, Jocelyn Ojochide, and Jana Mazancová', title: 'Barriers to Water Access in Rural Communities: Examining the Factors Influencing Water Source Choice', journal: 'Water', issue: 'vol. 13, no. 19, 2021, article 2755', url: 'https://doi.org/10.3390/w13192755', scope: 'Survey and interviews in three local government areas in Kogi State.'},
  beshiru: {short: 'Beshiru et al. (2018)', author: 'Beshiru, Abeni, et al.', title: 'Assessment of Water Quality of Rivers That Serve as Water Sources for Drinking and Domestic Functions in Rural and Pre-Urban Communities in Edo North, Nigeria', journal: 'Environmental Monitoring and Assessment', issue: 'vol. 190, no. 7, 2018, article 387', url: 'https://doi.org/10.1007/s10661-018-6771-7', scope: 'Water-quality testing in five Edo North rivers across wet and dry seasons.'},
  isukuru: {short: 'Isukuru et al. (2024)', author: 'Isukuru, Efe Jeffery, et al.', title: 'Nigeria’s Water Crisis: Abundant Water, Polluted Reality', journal: 'Cleaner Water', issue: 'vol. 2, 2024, article 100026', url: 'https://doi.org/10.1016/j.clwat.2024.100026', scope: 'A literature review of water pollution, scarcity, and coordinated management in Nigeria.'},
  ordinioha: {short: 'Ordinioha (2011)', author: 'Ordinioha, B.', title: 'A Survey of the Community Water Supply of Some Rural Riverine Communities in the Niger Delta Region, Nigeria: Health Implications and Literature Search for Suitable Interventions', journal: 'Nigerian Medical Journal', issue: 'vol. 52, no. 1, 2011, pp. 13–18', url: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3180744/', alternate: 'https://pubmed.ncbi.nlm.nih.gov/21968510/', scope: 'A survey and facility inventory in selected Niger Delta riverine communities. The methods describe 21 communities and the results report 22. At assessment, 89 of 374 facilities worked and 285 did not. These figures describe that study sample.'},
  wada: {short: 'Wada et al. (2021)', author: 'Wada, Ojima Z., et al.', title: 'Dependence of Rural Communities on Unsafe Water Sources—Case Study of Tinda Village, Northeastern Nigeria', journal: 'International Journal of Environment and Climate Change', issue: 'vol. 11, no. 2, 2021, pp. 76–87', url: 'https://doi.org/10.9734/IJECC/2021/v11i230364', alternate: 'https://www.researchgate.net/publication/351083492_Dependence_of_Rural_Communities_on_Unsafe_Water_Sources_-_Case_study_of_Tinda_Village_Northeastern_Nigeria', scope: 'A case study of water sources and household access in Tinda Village, northeastern Nigeria.'},
  nwinyi: {author: 'Nwinyi, Obinna C., et al.', title: 'Review of Drinking Water Quality in Nigeria: Towards Attaining the Sustainable Development Goal Six', journal: 'Annals of Science and Technology', issue: 'vol. 5, no. 2, 2020, pp. 58–77', url: 'https://doi.org/10.2478/ast-2020-0014', scope: 'Further reading. A review of drinking-water quality and progress toward Sustainable Development Goal 6.'},
  olagunju: {author: 'Olagunju, Opeyemi', title: 'Enduring until Nightfall', journal: 'UNICEF Nigeria', issue: '14 July 2025', url: 'https://www.unicef.org/nigeria/stories/enduring-until-nightfall', scope: 'Further reading. Reporting on water and sanitation in Nabuken, Adamawa State.'},
};
const cardSources = [['wada','beshiru'], ['aikowe','wada'], ['ordinioha'], ['isukuru','aikowe'], ['isukuru','ordinioha','beshiru']];
