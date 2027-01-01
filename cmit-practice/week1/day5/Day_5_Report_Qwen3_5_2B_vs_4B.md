# My recommendation: Qwen3.5-4B

## My business and its customer questions
My business is a small bakery-café in Pakistan with reading seats, a garden and a flower shop. My customers are students, children, families and people ordering for birthdays and Eid. I tested 20 questions (7 English, 7 Roman Urdu, 6 Urdu) on bundles, orders, delivery, storage, complaints, marketing, budget, decoration and prices.

## The model I choose
I choose Qwen3.5-4B if the extra GPU memory is available, with a person checking Urdu and food safety answers.
- Quality: 28 out of 40, compared with 13 for 2B.
- Urdu average: 1.17 out of 2, compared with 0.17.
- Average answer time: 9.82 s, compared with 8.31 s.
- Peak GPU memory: 8.63 GB, compared with 4.21 GB.

## Five failures
**1. Question 6 (4B):** How should we pack and dispatch cream cakes by motorbike in summer so they do not melt or get damaged?
- Wrong answer: Wrap each cake individually in plastic wrap before placing it in the box to prevent sticking.
- My reason: Good cooling advice, but plastic wrap would damage the cream.

**2. Question 16 (4B):** Bakery-cafe shuru karne se pehle rent, equipment, staff, ingredients, licences aur monthly expenses ka budget kaise banaun?
- Wrong answer: Equipment aur licenses ke liye kam az kam 2-3 lakh PKR ki reserve money zaroori hai.
- My reason: Gives some budget tips, but the equipment amount is far too low.

**3. Question 17 (2B):** Website par online order aur advance payment ka system kaise shuru karein?
- Wrong answer: Advance payment ke liye customer ko payment gateway jaise Paytm ya PhonePe ka link dikhana padega.
- My reason: Suggests Indian payment apps, includes Chinese text and goes off topic.

**4. Question 19 (2B):** Mai café ki decoration kis trhan kru k wo sab se anokha or khubsurat lagy or kuch alag b ho, mahol esa ho k log lambe arse tk bethna psd krain?
- Wrong answer: Mere paas café ka naam, adress aur opening hours nahi hain, to main unki specific decoration ke baare mein jaan nahi sakta.
- My reason: Refuses to answer a simple request for decoration ideas.

**5. Question 20 (2B):** Bakery mai kon kon se item rakhe jain jo log shok se khain or taliba or bache b khareed sakein jaib kharach se, kuch items mehngy b ho k log birthdays a k kr sakein or cake ghr le ja sakein. kuch meethe k sath kuch namkeen b ho khane ko pr ietms bakery k hi hon, or har aik item ki price kya rakhein.
- Wrong answer: Har item ki price 500 se 3000 PKR ke range mein rakhein jo budget-friendly ho.
- My reason: No proper item list or item prices. Prices are high for students.

## One weakness and what I would test next
Weakness: Qwen3.5-4B still uses some wrong Urdu words.
Next: I would improve the Urdu answers and test again.
