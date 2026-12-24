# English content for Ha Giang With Matt. Text taken from the original site.
WA_NUMBER = "+84 983 648 362"

MONTHS = [
    ("Sep–Nov, Mar–May", "The best months. Clear light, dry roads, comfortable temperatures.", True),
    ("Dec–Feb", "Spectacular, and genuinely cold at altitude. Bring more layers than you think.", False),
    ("Jun–Aug", "Green and wet, with the waterfalls at their best — and the months when landslides happen. I will tell you honestly if your dates are a bad window.", False),
]

RESERVE = [
    "To reserve: 30% deposit plus a photo of your passport page — I need it for the border permit.",
    "Pay by bank transfer: Wise, PayPal, or straight into my bank account.",
    "Free cancellation up to 7 days before you start. Cancel later than that and the deposit is not refunded. If I cancel for weather, you get everything back or a free date change — your call.",
    "Travelling solo? Very welcome — add 1,000,000₫ to the price for the extra running cost. Children aged 14–17: 5–10% off.",
]

TOURS = [
 dict(slug="classic-loop", name="The Classic Loop", kind="On the bike", days="3 days · 2 nights",
  meta="3 days · 2 nights · max 5 guests", img="guests-boat", hero="matt-guests-canyon", hero_m="guests-boat",
  lede="Ma Pi Leng, the Nho Que river and the border road — the whole Ha Giang Loop in three days, ridden by someone who lives on it.",
  card=["Ma Pi Leng, Nho Que river, Lung Cu", "Two boat trips, lunch on the water at Ban An", "Homestays in Dong Van & Du Gia"],
  from_=190, mostly="Riding", effort=1, cmp_price="Self-drive $190 · Easy rider $230",
  intro=["Every big name on the Ha Giang Loop — Tham Ma, Lung Cu, Ma Pi Leng, Nho Que — plus the homestay tables and quiet valleys the convoys never stop at.",
         "Day one climbs from Ha Giang City to the stone plateau. Day two is the one people come for: Ma Pi Leng ridden slowly, then down to the green water. Day three belongs to the water and the crafts.",
         "Maximum five guests. No convoy. I lead the trip myself, or a local guide I work with leads it — you will know their name before you arrive."],
  facts=[("Duration","3 days","2 nights"),("On the water","2 boats","Nho Que + Ban An"),("Group","2–5","always private"),("Your bike","WR155","ride it or sit behind your rider")],
  diff=[("The whole Loop, properly closed","Ha Giang → Dong Van → Meo Vac → Du Gia → Ha Giang. No backtracking, no van shortcut."),
        ("You eat where people actually live","Homestay kitchens in Dong Van and Du Gia, lunch on a boat at Ban An. Never a tour menu."),
        ("Craft villages, not craft shops","Lung Tam linen, hand-woven and indigo-dyed the way it always has been — and you get to try it."),
        ("You know who is guiding you","Not a call centre. Matt leads the trip himself, or a local guide he works with — and you will know their name before you arrive.")],
  route=[
   ("Day 1 · Passes and the border","Ha Giang City → Lung Cu → Dong Van","A full riding day · night in a Dong Van homestay",[
     ("Coffee, then the keys","Breakfast, bulky bags into the locker, pick your helmet, route briefing — and we ride."),
     ("Thuan Hoa, Can Ty, Tham Ma","The Boong waterfall viewpoint, Can Ty pass, Lao Va Chai, then the switchbacks everyone photographs. Lunch in Yen Minh."),
     ("The palace, the village, the flag","The H'mong King's Palace, Lo Lo Chai at the foot of the hill, and the tower at Lung Cu — the northernmost point of Vietnam."),
     ("Dong Van after dark","Dinner with our homestay family, then the old quarter — a fire, music, and shophouses a hundred years old.")]),
   ("Day 2 · The big one","Dong Van → Ma Pi Leng → Du Gia","Boat on the Nho Que · night in Du Gia village",[
     ("Ma Pi Leng, slowly","One of Vietnam's four great passes — ridden with the stops your guide knows, not the ones on the map."),
     ("Down to the green water","A boat on the Nho Que, between limestone walls five hundred metres below the road. Then Meo Vac town."),
     ("The valley road to Du Gia","Lunch at Mau Due, then Tham Luong waterfall and down into Du Gia — the village the Loop rushes through."),
     ("A night that runs long","Family dinner at the homestay, rice wine if you want it, and whoever is still up when the music starts.")]),
   ("Day 3 · Water, craft and the road home","Du Gia → Lung Tam → Ha Giang City","Tour ends 7:00pm · night bus 9:00pm",[
     ("Morning under the waterfall","Breakfast at the homestay, a swim at Tham Luong, and a walk through Du Gia before the heat."),
     ("Lunch on the river","Over the Duong Thuong road to the Ban An wharf, onto a boat, and lunch eaten on the water."),
     ("Indigo, by hand","Lung Tam weaving village — linen stripped, spun and dyed the old way. Then Thai An waterfall for the last swim."),
     ("7:00pm — the end","Back the empty Thuan Hoa road. Hot shower, tea, somewhere to repack. We drive you to the night bus or call your car.")])],
  effort_rows=[("1","Ha Giang → Dong Van","Full riding day"),("2","Dong Van → Ma Pi Leng → Du Gia","Full riding day + boat"),("3","Du Gia → Lung Tam → Ha Giang","Moderate + two swims")],
  right="This is the Loop done well — riding days, short walks, two swims. No trekking day, no gear to carry. If you want a full off-road day and a hike to a hidden waterfall, take Off The Map instead. Age 14 and over.",
  incl=["Sleeper bus Hanoi ⇄ Ha Giang","Your guide, all three days","Border area permit, arranged before you arrive","2 nights: Dong Van and Du Gia homestays","All meals and drinking water","Yamaha WR155 — ride it yourself or sit behind your rider","Petrol for the whole route","Nho Que and Ban An boat tickets","Helmet, pads, raincoat, dry bag","Luggage locker in Ha Giang City","Every entrance and parking fee","Hot shower before your night bus","My phone, 24/7"],
  excl=["Travel insurance — required","Drinks and personal expenses","Tips — never expected"],
  bring=["A small backpack — the only bag you carry","Trainers or walking shoes, not sandals","Swimwear — you'll swim twice","Warm layer, rain jacket, sun cream","Power bank and some cash"],
  price_intro="Permit, bike, petrol, both nights, every meal, both boats, every entrance fee. You will not be asked for cash on the road.",
  prices=[("Easy rider","$230","you sit, I ride"),("Self-drive","$190","your own bike")],
  options=["Easy rider — $230","Self-drive — $190"], extra_note=None,
  photos=["guests-boat","boat-rest","matt-nho-que"]),

 dict(slug="off-the-map", name="Off The Map", kind="On the bike + on foot", days="4 days · 3 nights",
  meta="4 days · 3 nights · max 5 guests", img="trekking", hero="offroad-ridge",
  lede="Dirt roads, a hidden waterfall, and the villages the Ha Giang Loop drives straight past.",
  card=["A full off-road day before the Loop", "Two trek days, lunch in a Dao kitchen", "Kayak the Nho Que · optional cliff camp"],
  from_=245, mostly="Riding + trekking", effort=3, cmp_price="From $245",
  intro=["If you came to Vietnam to ride — not to sit in a line of thirty bikes behind a flag — this is the trip that starts where the tarmac ends.",
         "Day one never touches the main Loop. We ride dirt tracks west to a cave and to Khau Lan — a waterfall with no ticket booth and usually nobody in it. Lunch is on the floor of a Dao family home. Sunset is from a H'mong villa.",
         "Then the famous road, properly: Lung Cu on the Chinese border, Dong Van old quarter, silver hammered by hand in Lao Xa, hemp stripped and indigo-dyed the way it always has been. A kayak on green water. A night on the White Cliff, if you want it."],
  facts=[("Duration","4 days","3 nights"),("On foot","2 trek days","Khau Lan + the villages"),("Group","2–5","always private"),("Your bike","WR155","ride it or sit behind your rider")],
  diff=[("A full off-road day before the Loop starts","Dirt tracks, a cave, a trek to Khau Lan. No tour bus in sight."),
        ("You eat where people actually live","Dao kitchens, H'mong villas, homestay tables. Never a tour menu."),
        ("Craft villages, not craft shops","Lao Xa silver and hand-dyed hemp — and you get to try both."),
        ("You know who is guiding you","Not a call centre. Matt leads the trip himself, or a local guide he works with — and you will know their name before you arrive.")],
  route=[
   ("Day 1 · Off-road and trekking","Ha Giang City → Khau Lan → H'mong villa","3–4 hours on foot · the hardest day, taken while your legs are fresh",[
     ("Off the tarmac by mid-morning","Night bus in, shower, eat, meet your bike. Then west on dirt tracks the Loop never turns onto."),
     ("A cave, then the trek to Khau Lan","Leave the bikes and walk down through forest to a wild waterfall — cold, deep, swimmable. No gate, no crowd."),
     ("Lunch with a Dao family","Cooked over fire in their kitchen, eaten on the floor with them. Whatever the hillside gave that morning."),
     ("Sunset at the villa","Ride out to a H'mong villa for the light, then dinner and the night there.")]),
   ("Day 2 · The border and the craft villages","→ Lung Cu → Dong Van","A full riding day · night in Dong Van",[
     ("North to the border","Can Ty pass in early light, the Tham Ma switchbacks, then the flag tower at Lung Cu, looking into China."),
     ("Hemp and silver, by hand","An hour with a family stripping, pounding and indigo-dyeing hemp. Then Lao Xa, where silver is still hammered in a courtyard. You try both."),
     ("Dong Van old quarter","Hundred-year-old shophouses, a coffee, dinner wherever smells best. Our own homestay — or upgrade if you'd rather.")]),
   ("Day 3 · The big one","Dong Van → Ma Pi Leng → Du Gia","Kayak · camp on the White Cliff, or a homestay in Du Gia",[
     ("Ma Pi Leng, slowly","The pass everyone comes for — ridden with the stops your guide knows, not the ones on the map."),
     ("Kayak on the green water","Between limestone walls, five hundred metres below the road. No engine, no queue."),
     ("Your choice for the night","Standard: a family homestay in Du Gia. Or sleep in a tent on the White Cliff itself — our camp, gear carried up, dinner cooked on the ledge.")]),
   ("Day 4 · The quiet road home","Du Gia → Thuan Hoa → Thon Tha","2–3 hours on foot · tour ends 7:00pm · night bus 9:00pm",[
     ("The Thuan Hoa road","Back the long, empty way. Terraces, small hamlets, almost no traffic — the best last ride in the province."),
     ("Thon Tha, on foot","A Tay village minutes from the city that every Loop tour drives past on the way to the bus station. Stilt houses, water wheels, rice terraces."),
     ("Waterfall No. 6","One last swim, and a proper meal to finish."),
     ("7:00pm — the end","Hot shower, somewhere to repack. We drive you to the night bus or call your car.")])],
  effort_rows=[("1","3–4 hours on foot","Hard — the big one"),("2","Under 1 hour","Easy"),("3","1–2 hours + kayak","Moderate"),("4","2–3 hours","Moderate")],
  right="Day 1 is a real hill day on forest trails. If you walk or hike now and then, you'll love it. You never carry more than a day pack. Age 14 and over.",
  incl=["Sleeper bus Hanoi ⇄ Ha Giang","Your guide, all four days","Border area permit, arranged before you arrive","3 nights: H'mong villa, Dong Van, Du Gia","All meals and drinking water","Yamaha WR155 — ride it yourself or sit behind your rider","Petrol for the whole route","Kayak and safety equipment","Helmet, pads, raincoat, dry bag","Pick-up and drop-off in Ha Giang City","Every entrance and parking fee","Hot shower before your night bus","My phone, 24/7"],
  excl=["Travel insurance — required","Drinks and personal expenses","Tips — never expected"],
  bring=["A small backpack — the only bag you carry","Walking shoes — two trek days, not sandals","Swimwear — you'll swim twice","Warm layer, rain jacket, sun cream","Power bank and some cash"],
  price_intro="Permit, bike, petrol, every night, every meal, every entrance fee. You will not be asked for cash on the road.",
  prices=[("Easy rider · 2 guests","$310","per person"),("Easy rider · 3–5 guests","$275","per person"),("Self-drive · 2 guests","$275","per person"),("Self-drive · 3–5 guests","$245","per person")],
  options=["Easy rider","Self-drive","Mix — some ride, some sit"],
  extra_note="Sleep on the White Cliff — add 1,200,000₫ (about $46) per person. Tent, all camping gear carried up for you, and dinner cooked on the ledge. Refunded in full if the weather moves us indoors.",
  photos=["cave-group","offroad-group","offroad-stop"]),

 dict(slug="cao-bang", name="Ha Giang → Cao Bang", kind="On the bike · one guest per rider", days="5 days · 4 nights",
  meta="5 days · 4 nights · ±560 km · one guest, one rider", img="ban-gioc", hero="ban-gioc", hero_m="switchbacks",
  lede="Five days on the back of a bike, zero worries — and four nights beyond where the tour buses turn around.",
  card=["±560 km of quiet border country", "Sunrise at Ban Gioc Waterfall", "Limousine bus back to Hanoi included"],
  from_=549, mostly="Long-distance riding", effort=2, cmp_price="$549 per person",
  intro=["Sit back on a Yamaha WR155 while your rider takes the handlebars — one guest, one rider, so every stop is your stop.",
         "We climb the legendary passes of Ha Giang, drift along the emerald Nho Que River, then keep going into the quiet, wild border country of Cao Bang: past Lo Lo and Tay villages, over the 14-turn Me Pia Pass, all the way to Ban Gioc Waterfall — and we sleep right next to it, so you see it at sunrise before anyone else arrives.",
         "Meals, rooms, water and even your limousine bus ticket back to Hanoi are all taken care of."],
  facts=[("Duration","5 days","4 nights"),("Riding","±560 km","total"),("Style","1 : 1","one guest, one rider"),("Route","Ha Giang","to Cao Bang")],
  diff=[("You sleep next to Ban Gioc","Sunrise at the waterfall, before the day-trippers arrive. Most tours miss this — it is the best moment of the trip."),
        ("Beyond the Loop, into Cao Bang","The quiet stretch from Meo Vac to Bao Lac is your rider's personal favourite. Few tourists ever see it."),
        ("No licence, no stress","You ride pillion behind an experienced local rider. Nothing to arrange, nothing to prove at a police check."),
        ("You know who is guiding you","Matt, or a local rider he works with. You will know their name before you arrive.")],
  route=[
   ("The night before","Hanoi → Ha Giang","Sleeper bus, included",[
     ("Evening","Leave your big bags at your hotel in Hanoi — the trip ends in Cao Bang and the limousine brings you back. Board the overnight sleeper bus to Ha Giang.")]),
   ("Day 1","Ha Giang → Dong Van","150 km · riding with plenty of stops",[
     ("Morning","The bus arrives early: breakfast, meet your rider, helmet on. We climb Bac Sum Pass to Quan Ba Heaven Gate for the Twin Mountains view."),
     ("Midday","Lunch in Yen Minh town, then the H'Mong King's Palace and the winding Tham Ma Pass."),
     ("Evening","Night 1 — Dong Van old town. Private room, hot shower, comfortable bed.")]),
   ("Day 2","Dong Van → Meo Vac","22 km · a short distance and a long, slow day",[
     ("Morning","Ma Pi Leng Pass and the emerald Nho Que River far below. We take our time — coffee with a view included."),
     ("Midday","Boat trip through Tu San Canyon on the Nho Que — included. It is a popular stop and can be busy; it is still one of the great sights of the north."),
     ("Evening","Night 2 — Meo Vac. Private room.")]),
   ("Day 3","Meo Vac → Bao Lac → Pac Bo","~175 km · the longest day, and the quietest road",[
     ("Morning","We leave the crowds behind. The road from Meo Vac to Bao Lac sees few tourists — villages of the Lo Lo and Tay people, and your rider's favourite stretch."),
     ("Afternoon","Over the 14-turn Me Pia Pass into Cao Bang province."),
     ("Evening","Night 3 — Pac Bo, near the border. Private room.")]),
   ("Day 4","Pac Bo → Phong Nam → Ban Gioc","~125 km through limestone valleys",[
     ("Morning","Through Cao Bang's limestone valleys and the rice fields of Phong Nam."),
     ("Afternoon","Arrive at Ban Gioc Waterfall — one of the largest waterfalls in Southeast Asia, right on the China border."),
     ("Evening","Night 4 — sleeping near the falls, so the morning is yours before the buses arrive.")]),
   ("Day 5","Ban Gioc → Cao Bang → Hanoi","85 km · then the limousine home",[
     ("Sunrise","Sunrise at Ban Gioc Waterfall — just you and the sound of the water."),
     ("Morning","Explore Nguom Ngao Cave, then a relaxed ride to Cao Bang city with stops along the way."),
     ("Afternoon","Your rider helps you board the limousine bus to Hanoi — ticket included, reclining seats, arriving around 10:00 PM.")])],
  effort_rows=[("1","Ha Giang → Dong Van","150 km"),("2","Dong Van → Meo Vac","22 km + boat, relaxed"),("3","Meo Vac → Pac Bo","~175 km, the longest"),("4","Pac Bo → Ban Gioc","~125 km"),("5","Ban Gioc → Cao Bang","85 km, then the limousine")],
  right="No licence needed and nothing to ride yourself — you sit behind an experienced local rider for the whole route. This is the longest trip on offer and the only one that leaves Ha Giang province.",
  incl=["Sleeper bus Hanoi → Ha Giang","Professional easy rider guide, one to one","Yamaha WR155 motorbike","Helmet and rain gear","All meals on tour","4 nights private room — hotel or guesthouse","Drinking water","Tu San Canyon boat trip on the Nho Que","Limousine bus ticket to Hanoi","Souvenir gift"],
  excl=["Drinks and personal expenses","Travel insurance","Tips — optional"],
  bring=["Small day bag","Sunscreen and sunglasses","Warm layer for the passes","Comfortable shoes","Camera or GoPro","Personal medication"],
  price_intro="Everything above is in the price, including both buses. Leave your big bags at your hotel in Hanoi — this trip ends in Cao Bang.",
  prices=[("Easy rider","$549","per person, one guest to one rider")],
  options=["Easy rider — $549"], extra_note="If it rains: we skip the less important viewpoints and ride straight to the next sight or to the hotel. Safety first.",
  photos=["switchbacks","cfmoto-pillion","ban-gioc-group"]),

 dict(slug="forest-and-stone", name="Forest & Stone", kind="On foot", days="5 days · 4 nights",
  meta="5 days · 4 nights · max 5 guests · two trek days", img="pine-trek-2", hero="pine-trek-3",
  lede="Two treks, one cliff. Open in the forest above Quan Ba, close in the Tay villages of Ha Giang — and camp on Ma Pi Leng in between.",
  card=["Two full trekking days", "A tent on the Ma Pi Leng cliff", "90 minutes kayaking at Khau Vai"],
  from_=345, mostly="Trekking", effort=3, cmp_price="From $345",
  intro=["Some places only make sense at walking pace. This week is for people who would rather feel a trail underfoot than watch the mountains slide past from a saddle — and who want one night where the view is the whole point.",
         "Forest & Stone opens and closes on foot. Day one is a full day trekking the forest and karst above Quan Ba, before you have seen a single viewpoint. Day five ends in the Tay villages just outside Ha Giang City — stilt houses, water wheels, and a waterfall almost nobody on the Loop ever reaches.",
         "Between them sits a kayak on quiet water and a night camping on the white cliff of Ma Pi Leng, five hundred metres above the Nho Que River."],
  facts=[("Duration","5 days","4 nights"),("On foot","2 trek days","+ the cliff walk"),("Group","2–5","always private"),("Your bike","WR155","with your own local rider")],
  diff=[("Two full trekking days","Not one photo-stop stroll, but two proper days on foot — the Khau Lan forest above Quan Ba to open, the Tay villages and Waterfall No. 6 to close. Plus the cliff walk in the middle."),
        ("You sleep on Ma Pi Leng","A tent on the ledge itself, 500m above the river. Sunset over the gorge, mist coming off the water at breakfast. Your gear goes ahead by motorbike — you carry a day pack and nothing else."),
        ("Villages other tours skip","Thon Tha and Thon Thanh are Tay villages minutes from Ha Giang City, and almost every Loop tour drives straight past them to the bus station. You finish your week there, on foot, instead of in a car park."),
        ("You know who is guiding you","Not a call centre, and not a driver you meet on the morning of departure. Your guide is Matt or a local trekking guide he works with — and you will know their name before you arrive.")],
  route=[
   ("Day 1 · Trekking day","Ha Giang → Khau Lan → Quan Ba","5–6 hours trekking · overnight in a Quan Ba homestay",[
     ("Arrive, then walk","Your night bus gets in around 4:30am — you sleep, shower and eat first. We ride the short way north to Quan Ba, leave the bikes, and spend the whole day on foot."),
     ("Khau Lan forest and karst","Forest trails, limestone ridges and terraced fields between Dao and Hmong hamlets that no road reaches. The hardest walk of the week, taken while your legs are fresh."),
     ("Evening","Down into the valley for dinner and the night at a family homestay in Quan Ba.")]),
   ("Day 2 · Riding day","Quan Ba → Dong Van","An easy day on the bike · overnight in Dong Van",[
     ("Morning","Can Ty Pass in the early light, then Yen Minh for lunch and the switchbacks of Tham Ma. The Hmong King's Palace at Sa Phin."),
     ("Hemp, by hand","An hour with a family in Thai Phin Tung who still process hemp the old way — stripping, pounding, indigo dyeing. You get your hands on the loom."),
     ("Evening","Into Dong Van. The old quarter is yours after dark: hundred-year-old shophouses, a coffee, dinner wherever smells best.")]),
   ("Day 3 · The night this trip is built around","Deo Gio → Khau Vai → the cliff","2.5 hours trekking · overnight in a tent on Ma Pi Leng",[
     ("Early — Deo Gio","Coffee at a small place with the Chinese border in view. The sort of stop that exists because your guide knows the owner."),
     ("Late morning — Khau Vai","Ninety minutes in a kayak on still green water between limestone walls. A quieter way onto the water than the busy Nho Que boats — no engine, no queue."),
     ("2:30pm — the walk","Five kilometres along a ledge cut into the white limestone, railed on the drop side, moderate and never technical. Around two and a half hours with stops."),
     ("5pm — camp","Tents up, dinner cooked on the ledge, and sunset over Tu San Canyon. In the morning: mist on the water, and coffee before anyone else in the province is awake.")]),
   ("Day 4 · Easy day","White Cliff → Du Gia","2 hours trekking · overnight in Ha Giang City",[
     ("Sunrise, then out","Up before six for the mist over the gorge, coffee at camp, then two hours back along the ledge to the road. Lunch in Pa Vi, below the cliff you slept on."),
     ("The waterfall","South through the quiet half of the province to Du Gia. The waterfall is cold and deep enough to swim — the reward for four days of walking, and the easy day on purpose."),
     ("Back to the city","The ride back to Ha Giang and a real bed — a hot shower, a proper rest, and legs ready for the final trek. Dinner in town.")]),
   ("Day 5 · Trekking day","Ha Giang City → Thon Tha → Thon Thanh","3–4 hours trekking · tour ends 5:30pm · night bus 9:00pm",[
     ("Straight from the city","Breakfast, then a short ride out of Ha Giang City to where the trail begins — Thon Tha is only minutes away, so there is no long transfer to eat into your morning."),
     ("On foot — Thon Tha and Thon Thanh","Through two Tay villages on foot: thatched stilt houses on the edge of the rice terraces, water wheels, and a lunch cooked by the family whose home you sit in. Then down to Waterfall No. 6. Gentler than day one, by design."),
     ("The last evening","You finish at a Tay family's house around 5:30pm — hot shower, somewhere to repack, dinner with the family. We drive you to the night bus at 9pm.")])],
  effort_rows=[("1","5–6 hours","Hard — the big one"),("2","Under 1 hour","Easy"),("3","2.5 hours","Moderate"),("4","2 hours","Easy"),("5","3–4 hours","Moderate")],
  right="Day 1 is a genuine hill day — 5 to 6 hours on forest and karst trails. If you walk or hike regularly and can manage a long day out, you will love it. No exposure beyond the railed ledge, and you never carry more than a day pack. Age 14 and over.",
  incl=["Sleeper bus Hanoi ⇄ Ha Giang","Your guide, all five days","Border area permit — arranged before you arrive","4 nights: homestays in Quan Ba and Dong Van, one night camping, and night 4 in Ha Giang City — homestay or hotel, your choice","All camping gear, and gear transport to camp","All 15 meals and drinking water","Yamaha WR155 with your own local rider","Pick-up and drop-off in Ha Giang City","Helmet, knee and elbow pads, raincoat, dry bag","Kayak and safety equipment at Khau Vai","Every entrance fee — no cash surprises","Hot shower and repack before your night bus","My phone, 24/7"],
  excl=["Travel insurance — required, must cover trekking and camping","Drinks and personal expenses","Tips — appreciated, never expected"],
  bring=["A small backpack — clothes for 5 days and 4 nights. This is the only bag you carry.","Proper walking shoes — this trip has two trek days, not sandals","A warm layer for the cliff night","Light rain jacket, sun cream, swimwear","Power bank, and cash for coffee"],
  price_intro="Leave your big suitcase at your hotel in Ha Giang — it will be there when you get back.",
  prices=[("2 guests","$395","per person"),("3–5 guests","$345","per person"),("Private SUV instead of motorbike","+$250","for the group, not per person")],
  options=["Motorbike with my own rider","Private SUV (+$250 for the group)"],
  extra_note="If it rains on camping night: we will not put you on that ledge in a storm. We check the forecast 48 hours ahead and again on the morning of day three. If conditions are unsafe we move you to a private homestay room in Pa Vi village below the cliff, and attempt the cliff walk as a day trek on day four morning if the sky clears. Everything else runs as planned.",
  photos=["bamboo-hiker","pine-trek-1","kayak"]),
]

WHY = [
 ("Local knowledge","Raised in Đồng Văn, in my mother’s Tày family. I know which market runs on which day, whose house we can stop at, and which viewpoint is worth the detour in this month's light."),
 ("Small groups","I take a handful of people, not a convoy. If you are the slow one, nobody is waiting for you with the engine running."),
 ("Real experiences","We eat where I eat. We stop where there is something to see, not where a shop pays commission. Some days that means an hour longer on the road."),
 ("Safety","Proper helmets, insured bikes, and a riding speed that makes people behind us impatient. I check the forecast before the itinerary — landslides here are not a rumour."),
 ("Flexibility","The plan is a draft. Rain, a festival, a road closure, or simply a village you do not want to leave yet — all of these are allowed to change the day."),
 ("Honesty","If your dates are wrong for Ha Giang, I will say so before you book. If something is not included, you will read it before you pay, not after."),
]

FAQ = [
 ("Is it safe for a solo female traveller?","This is the question I am asked most, and it deserves a real answer rather than a reassurance. You will be on the back of my bike or walking beside me the whole time. I ride slowly and I do not overtake on blind corners — most accidents on this loop are caused by riders in a hurry, and I have seen the results. Helmets are proper full-face ones, not the thin plastic kind. Homestays are places I know personally, and I will tell you in advance who else is staying. If at any point you want to stop, change the plan, or go back, you say so and we do it."),
 ("Self-drive or easy rider?","Both are available and there is no wrong answer. Take the rider if you have never ridden a manual bike — Ha Giang is not the place to learn, and day one of Off The Map is dirt. You can switch mid-trip if you change your mind — the price changes with it, since self-drive costs less than an easy rider."),
 ("Do I need a motorbike licence?","Not as a passenger. To ride your own bike in Vietnam you need a 1968-convention International Driving Permit covering motorbikes, plus your original national licence. Without them your travel insurance will not pay if anything happens, and police checks on the loop are common."),
 ("When should I not come to Ha Giang?","The rain arrives with the summer and stays into the early autumn, and that is when the landslides happen. Roads disappear, sometimes for days. September to November and March to May are the best months. December to February is spectacular and genuinely cold. Send me your dates and I will tell you what to expect."),
 ("How big are the groups?","Maximum five guests. Every trip is private — I do not merge groups. Travelling alone is fine: solo travellers add 1,000,000₫ to the price for the extra running cost."),
 ("What do I actually carry?","A small day pack, and nothing else. Big bags stay in a locker in Ha Giang City and are waiting for you when you get back."),
 ("What if the weather turns during the trip?","The plan bends around the sky. We may reverse a day, wait out a morning, or drop a road. If a camping night is unsafe you move to a private homestay room and the camping supplement is refunded in full. I will not put you somewhere dangerous to keep an itinerary intact."),
 ("How do I pay, and what if I cancel?","To reserve: a 30% deposit and a photo of your passport page, which starts the border permit. Pay by bank transfer — Wise, PayPal, or straight into my bank account. Free cancellation up to seven days before; cancel later than that and the deposit is not refunded. If I cancel for weather, you get everything back or a free date change, whichever you prefer."),
 ("Can you cater for vegetarian or allergy diets?","Yes. Tell me before you arrive and I will arrange it with the homestay families ahead of time rather than sprung on them at the door."),
 ("How do I get to Ha Giang from Hanoi?","By sleeper bus, around six to seven hours, usually overnight — and it is included in every trip. You arrive early in the morning, sleep and shower, and we start after breakfast."),
]

ABOUT = [
 ("h","Markets, not maps"),
 ("p","My mother's side is Tày. My grandmother traded goods across the Chinese border and carried them back to sell in the villages here — so my childhood happened in markets, in other people's languages, in houses that were not my own. Đồng Văn was a small place then. Nobody came here on a motorbike loop."),
 ("p","That is how I learned Ha Giang. Not from a map, and not from a guiding course."),
 ("h","Eighteen, carrying somebody else's bags"),
 ("p","I started at eighteen, carrying gear for a cook who took people into the forest. I was the support, not the guide. What I remember is the energy foreigners brought with them — they asked questions about my own province that I had never thought to ask."),
 ("p","That was 2018. Then I tried a different life — school in Hanoi, then a desk in an office, building websites and writing content for companies. It did not hold me. In 2022 I came home, and my first guiding job came from a message on Facebook: someone trusted me before I had any right to be trusted. I guided until 2024, took a year away, and in 2026 I am back on these roads."),
 ("img","matt-nho-que","Above the Nho Que river"),
 ("h","The night I got lost on my own mountain"),
 ("p","This is embarrassing to write down. I got lost on Mã Pì Lèng — the place I know better than my own street."),
 ("p","It was a few friends and me, on our own time, looking for a viewpoint nobody had photographed yet. We started from the Nho Quế river late in the afternoon, which was the first mistake. The ridge between Bản Mồ and Thiên Hương runs like the spine of some animal — you climb one vertebra and there is another behind it, and another. The higher we went, the colder it got, and then it started to rain."),
 ("p","We took our wet clothes off and packed dry leaves around ourselves in a crack in the rock. Wet cloth pulls the heat straight out of you. That is not a technique I learned in a course; it is a thing people here know."),
 ("p","We reached the top in the dark and there was no way down."),
 ("p","What saved us was maize. Hmong families farm those slopes, and where there is maize there is a path — a thin one they cut themselves to reach new ground. We found it and walked it through the forest, in the rain, on red mud, most of the night."),
 ("pull","When I say we are turning back, or waiting a day, or not taking that road — I am not being careful with your holiday. I am being careful because I know exactly how fast this place stops being beautiful."),
 ("h","What I think decent travel looks like here"),
 ("p","Two things, mostly."),
 ("p","The first is the sky. You do not argue with the weather in Ha Giang. The rain comes with the summer and stays into the early autumn, and the landslides are not a rumour. I read the forecast before I read the itinerary, and if your dates are wrong I will tell you before you pay, not after."),
 ("p","The second is how people ride. The thing that genuinely angers me about tourism here is the way some drivers ride — fast, overtaking blind, racing to keep an itinerary. There have been many accidents. Not near-misses. Accidents. I ride slowly enough that people behind us get impatient, and I have made my peace with that."),
 ("img","matt-guests-canyon","With guests in the Tu San canyon"),
 ("h","Where I am now"),
 ("p","Still in Ha Giang. No family of my own yet. English and Vietnamese, plus enough Tày and Hmong from growing up around neighbours to get us further in a village than a phrasebook would."),
 ("p","I lead most trips myself; when I cannot, a local guide I work with does, and you will know their name before you arrive. Groups are never more than five. That is not a marketing decision — it is the largest number of people we can actually look after on these roads."),
 ("h","Come and see whether I am telling the truth"),
 ("p","I am not going to tell you this is the best tour in Vietnam. I do not know that, and neither does anyone who says it. Tell me when you are coming and I will tell you honestly whether it is a good time to come."),
]

GALLERY = [
 ("matt-nho-que","Above the Nho Que river","t"),("kayak","Kayaking below the road","w"),("boat-rest","A rest in the canyon","t"),
 ("angel-eye-valley","Angel's Eye mountain, Cao Bang",""),("horse","Meeting the locals",""),("river-play","A cold river on a hot day","w"),
 ("offroad-stop","Coffee stop, off-road day",""),("river-selfie","The best part of the day",""),
]
GALLERY_MORE = [
 ("ban-gioc","Ban Gioc Waterfall, Cao Bang","w"),("matt-angel-eye","Waiting out the mist","t"),("offroad-group","Off-road crew, Ma Pi Leng","w"),
 ("guests-boat","On the Nho Que","t"),("flag-group","The flag at Lung Cu",""),("dao-family","With a Dao family",""),
 ("homestay-meal","Lunch, family style","w"),("riders-night","Night arrival in Ha Giang",""),
 ("valley","Dong Van valley","w"),("offroad-ridge","Off-road ridge above the valley","w"),("cave-group","Lunch stop below the cave","w"),("cave-guests","A rest on the karst",""),("pine-trek-3","Pine forest trail","w"),("bamboo-hiker","Through the bamboo",""),("switchbacks","Switchbacks on the way to Cao Bang","t"),("cfmoto-pillion","One guest, one rider — Angel's Eye","w"),("ban-gioc-group","Ban Gioc from the boat",""),("hmong-dress","Village festival dress",""),("meal","Homestay dinner",""),
]

RENTAL = dict(
 intro="Riding the Loop on your own? Every bike is serviced before it goes out and delivered free to your hotel in Ha Giang City.",
 perks=[("Free delivery","To your hotel in Ha Giang City, at the time you choose."),("Serviced before every trip","Brakes, tyres, chain and oil checked the day before."),("Gear included","Helmet, raincoat and luggage straps with every bike."),("Help on the road","Breakdown or flat tyre? Call me and I will arrange help as fast as the mountain roads allow.")],
 bikes=[
  dict(name="Honda Wave Alpha",kind="Semi-automatic",sub="110cc · gears, no clutch",img=None,fit="The classic Loop bike. Light, easy to learn on, cheap to run.",price=None),
  dict(name="Honda Wave Blade",kind="Semi-automatic",sub="110cc · gears, no clutch",img=None,fit="A newer semi-auto with disc brake — a step up in comfort on long days.",price=None),
  dict(name="Yamaha Exciter",kind="Manual",sub="150cc · clutch",img=None,fit="Quick and nimble on tarmac. For riders who already know a clutch.",price=None),
  dict(name="Honda XR150",kind="Enduro",sub="150cc · clutch",img=None,fit="Tall, tough and simple. Good on broken roads and light dirt.",price=None),
  dict(name="Yamaha WR155",kind="Enduro",sub="155cc · clutch",img="bikes-wr",fit="The bike we use on our own tours — long-travel suspension, built for dirt tracks and the full Loop.",price=None),
  dict(name="CFMoto 450MT",kind="Adventure",sub="450cc · clutch",img="cfmoto-angel-eye",fit="A real adventure bike for experienced riders: power for two-up touring and long border routes.",price=None),
 ],
 terms=[
  ("Deposit","Your passport details and 30% of the rental total."),
  ("Fuel","You fill it yourself — bikes go out with fuel to reach the first station."),
  ("Damage","Damage and scratches are paid by the renter. Bike insurance is available: 200,000–250,000₫ per day, depending on the bike."),
  ("Price","Same daily rate however long you rent."),
  ("Return elsewhere","Want to leave the bike in Hanoi or another province? Possible, for an extra transport fee — ask me."),
  ("Add a guide","Ride your own bike with a local guide alongside — ask for the price."),
 ],
 needs=["A licence that covers motorbikes — a 1968-convention International Driving Permit plus your original national licence","Travel insurance that covers motorbike riding — without the right licence it will not pay","Police checks on the Loop are common. If you have never ridden a manual bike, take an easy rider instead — Ha Giang is not the place to learn."],
)

REVIEW_LINKS = [
 ("Google","Read and write reviews on Google Maps",None),
 ("Tripadvisor","Read and write reviews on Tripadvisor",None),
 ("Facebook","Trip photos and messages on Matt's Facebook","https://www.facebook.com/bigtsosadbro/"),
]

# Schematic route maps: node positions on a 1000 x 440 board, then one leg per day.
# Distances are approximate road distances; Cao Bang figures come from Matt's own plan.
NODES = {
 "Hanoi":(560,420),"Ha Giang":(140,330),"Quan Ba":(200,235),"Khau Lan":(170,250),"H'mong villa":(225,205),"Yen Minh":(300,200),"Sa Phin":(360,115),
 "Lung Cu":(400,40),"Dong Van":(440,95),"Ma Pi Leng":(480,115),"Meo Vac":(520,140),"Khau Vai":(560,190),"Du Gia":(430,270),
 "Ban An":(330,305),"Lung Tam":(270,290),"Thuan Hoa":(230,270),"Thon Tha":(110,370),"Bao Lac":(640,230),"Pac Bo":(780,150),
 "Phong Nam":(880,185),"Ban Gioc":(960,205),"Cao Bang":(840,300),
}
MAPS = {
 "classic-loop":[("1",["Ha Giang","Quan Ba","Yen Minh","Lung Cu","Dong Van"],"~185 km"),("2",["Dong Van","Ma Pi Leng","Meo Vac","Du Gia"],"~95 km"),("3",["Du Gia","Ban An","Lung Tam","Ha Giang"],"~110 km")],
 "off-the-map":[("1",["Ha Giang","Khau Lan","H'mong villa"],"~55 km"),("2",["H'mong villa","Yen Minh","Lung Cu","Dong Van"],"~145 km"),("3",["Dong Van","Ma Pi Leng","Meo Vac","Du Gia"],"~95 km"),("4",["Du Gia","Thuan Hoa","Thon Tha"],"~95 km")],
 "cao-bang":[("1",["Ha Giang","Quan Ba","Yen Minh","Dong Van"],"150 km"),("2",["Dong Van","Ma Pi Leng","Meo Vac"],"22 km"),("3",["Meo Vac","Bao Lac","Pac Bo"],"~175 km"),("4",["Pac Bo","Phong Nam","Ban Gioc"],"~125 km"),("5",["Ban Gioc","Cao Bang"],"85 km")],
 "forest-and-stone":[("1",["Ha Giang","Khau Lan","Quan Ba"],"~45 km"),("2",["Quan Ba","Yen Minh","Sa Phin","Dong Van"],"~100 km"),("3",["Dong Van","Meo Vac","Khau Vai","Ma Pi Leng"],"~60 km"),("4",["Ma Pi Leng","Meo Vac","Du Gia","Ha Giang"],"~170 km"),("5",["Ha Giang","Thon Tha"],"~10 km")],
}
BUS = {"classic-loop":[("Hanoi","Ha Giang","Sleeper bus"),("Ha Giang","Hanoi","Night bus")],"off-the-map":[("Hanoi","Ha Giang","Sleeper bus"),("Ha Giang","Hanoi","Night bus")],
       "forest-and-stone":[("Hanoi","Ha Giang","Sleeper bus"),("Ha Giang","Hanoi","Night bus")],"cao-bang":[("Hanoi","Ha Giang","Sleeper bus"),("Cao Bang","Hanoi","Limousine")]}
# Booking options per tour: label, USD per person for 2 guests, for 3–5 guests (same if flat)
BOOK = {
 "classic-loop":[("Easy rider",230,230),("Self-drive",190,190)],
 "off-the-map":[("Easy rider",310,275),("Self-drive",275,245)],
 "cao-bang":[("Easy rider — one guest, one rider",549,549)],
 "forest-and-stone":[("Motorbike with my own rider",395,345),("Private SUV (+$250 for the group)",395,345)],
}

# Google Business Profile. Fill these in when Matt sends the links; leave None to show "coming soon".
GOOGLE = dict(maps_url=None, review_url=None, rating=None, count=None)

# Real reviews only, copied word for word. source: "Google", "Facebook" or "Messenger".
REVIEWS = [
 dict(name="Cindy C.", source="Messenger", date="", text="You are very smart and alert on all the road. You bring me to places that tourist don't go. You know the short cut ways. Keep it up! You are doing great.", url=None),
]
