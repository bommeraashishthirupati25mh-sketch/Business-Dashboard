/**
 * goSTOPS "Road Less Booked" traveller survey: creates a Google Form plus a linked response Sheet.
 * How to run (2 minutes):
 *   1. Open https://script.google.com and click "New project".
 *   2. Delete the sample code, paste this whole file, and click Run (▶). Allow the permissions it asks for.
 *   3. Open "Execution log": it prints the form link to share, and the responses Sheet link.
 */
function createGoStopsSurvey() {
  const form = FormApp.create('Young Traveller Survey 2026 (3 minutes)');
  form.setDescription('A 3-minute anonymous survey for a student case study on how young Indians (20–35) choose trips and stays. No personal details are collected.')
      .setCollectEmail(false).setProgressBar(true);

  form.addMultipleChoiceItem().setTitle('Your age').setChoiceValues(['Under 20', '20–24', '25–29', '30–35', 'Over 35']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('What best describes you?').setChoiceValues(['Student', 'Working (office)', 'Working (remote / hybrid)', 'Freelancer / self-employed', 'Other']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Which city do you live in?').setChoiceValues(['Mumbai / Pune', 'Bengaluru', 'Hyderabad', 'Delhi NCR', 'Other']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('How many leisure trips did you take in the last 12 months?').setChoiceValues(['0', '1–2', '3–5', '6+']).setRequired(true);
  form.addCheckboxItem().setTitle('Who do you usually travel with? (tick all that apply)').setChoiceValues(['Solo', 'Friends', 'Partner', 'Family', 'Colleagues']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('When do you usually travel?').setChoiceValues(['Weekends only', 'Long weekends / holidays', 'Weekdays when work allows', 'Any time']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Could you work remotely from a trip for 2–4 weekdays?').setChoiceValues(['Yes, easily', 'Sometimes', 'No']).setRequired(true);
  form.addCheckboxItem().setTitle('What matters most when choosing a stay? (pick up to 3)').setChoiceValues(['Price', 'Location / near the action', 'Safety', 'Cleanliness', 'Social vibe / meeting people', 'Views / nature', 'Good Wi-Fi & workspace', 'Reviews / ratings']).setRequired(true);
  form.addCheckboxItem().setTitle('What stops you from choosing a destination? (pick up to 3)').setChoiceValues(['Too expensive', 'Hard / long to reach', 'Nothing to do there', 'Not "my kind" of place', 'Safety concerns', 'No friends free to come', 'Bad weather / season']).setRequired(true);
  form.addCheckboxItem().setTitle('How do you usually discover places to stay? (tick all that apply)').setChoiceValues(['Instagram / reels', 'YouTube', 'Friends\' recommendations', 'Google / Maps', 'Booking apps (MakeMyTrip, Booking.com, Hostelworld)', 'Brand website / app']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Have you heard of goSTOPS hostels?').setChoiceValues(['Yes, and I have stayed with them', 'Yes, but never stayed', 'No']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Compared with other hostel brands (Zostel, The Hosteller, Moustache…), goSTOPS seems:').setChoiceValues(['Better', 'About the same', 'Worse', 'Don\'t know enough to say']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('When you think of Alibaug, what comes to mind first?').setChoiceValues(['Expensive villas / luxury weekends', 'Beaches & forts', 'Easy escape from Mumbai', 'Never thought about it', 'Other']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('Would you consider a 2–4 night WEEKDAY stay in Alibaug at a budget hostel (dorm ~₹600–900/night) with fast Wi-Fi, a ferry-friendly location and planned activities?').setChoiceValues(['Very likely', 'Somewhat likely', 'Unlikely', 'Very unlikely']).setRequired(true);
  form.addCheckboxItem().setTitle('What would make a weekday Alibaug trip a "yes" for you? (pick up to 2)').setChoiceValues(['Work-from-hostel deal (Wi-Fi + desk)', 'Ferry + stay combo price', 'Planned activities (kayaking, forts, cycling)', 'Group / friends discount', 'Weekday price far below weekend']).setRequired(true);
  form.addParagraphTextItem().setTitle('Anything else? Your best (or worst) hostel experience in one line (optional)');

  const ss = SpreadsheetApp.create('goSTOPS survey responses');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
  Logger.log('SHARE THIS FORM LINK: ' + form.getPublishedUrl());
  Logger.log('Responses sheet: ' + ss.getUrl());
}
