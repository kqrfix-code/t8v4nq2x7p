# TASK
Topic: WRITE THE TOPIC HERE
There are 17 angles below. The message you get says which ones are yours. Do yours one after another without stopping and without asking. After each angle write its rows to csv/ANGLE.csv (for example csv/time.csv), then go to the next angle at once.

Tools: use donsetch first for searching and reading, then websift and servo-fetch to crawl and open pages, then websearch and webfetch.

For each angle: search the web widely (English first, then Arabic, then the language of the country). Follow links, open the pages, prefer original documents and published data. Look on YouTube too: documentaries, interviews and lectures, and use what their pages say; give them type youtube.
Never invent. A row without a page you opened is not allowed. If something important was not found write a row with kind=gap that says what you looked for.
Leave out politics, religion and war.

Every csv file is UTF-8 and its first line is exactly:
kind,angle,claim,value,unit,date,name,lon,lat,series,x,source,url,type,read,agree,use,note

- kind: fact, place (name, lon and lat in decimal degrees), point (one value of a series: series = short english file name, x = year or label, value = plain number), video (a useful YouTube video), gap
- angle: the angle name. claim: one short plain sentence in Arabic. value: a plain number or date
- type: web, youtube, report or data. read: found. agree: how many independent sources say it. use: empty
- double quotes round every field that holds a comma
- every detail you find, small or big: 20 to 60 rows for each angle, one fact in each row

## Angles
1. time: exact dates, with day when known
2. place: exact places with coordinates of every site
3. object: the one object that carries the story: size, material, parts
4. money: who paid, how much, who earned
5. decision: the decision that changed everything, and the option refused
6. documents: original documents: annual report, contract, ruling, patent
7. cause: how it happened, step by step
8. numbers: full series year by year (use kind=point rows)
9. context: what else happened around it at the same time
10. counter: what the other side says, the strongest case against the usual version
11. before_after: the same place before and after
12. arab: the whole Arab and Muslim world, one by one, not only Egypt and Saudi Arabia: North Africa (Morocco, Algeria, Tunisia, Libya, Egypt, Mauritania), south of it (Senegal, Mali, Niger, Nigeria, Chad, Sudan, Somalia, Djibouti), the Levant, Iraq, the Gulf, Yemen, Turkey, Central Asia, Pakistan, Bangladesh, Indonesia, Malaysia, Brunei. Write what is really there and how big it is (largest factory, market, origin); where nothing exists write one gap row and move on. Saudi Arabia in most detail, then Kuwait, Bahrain and Qatar. For Saudi Arabia give no city or site. Search in Arabic, French, Turkish, Urdu and Indonesian too
13. visual: how the place and the object really look: colours, materials, shapes
14. unknown: what is disputed or nobody knows
15. affected: who was affected, how many (no names of private persons)
16. global: every country linked to it with date and number, and the countries where it does not exist and why
17. today: its effect now and the latest news

When all your files exist, stop and answer with the number of rows of each file.
