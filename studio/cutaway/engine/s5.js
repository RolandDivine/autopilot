const LIME='#C6FF3D';const X=module.exports={};
const A={skin:'#8d5636',hair:'#241a18'},Bk={skin:'#5f3a26',hair:'#17100e'},E={skin:'#e8b58c',hair:'#2a1c16'},Wh={skin:'#f0c39c',hair:'#8a4b20'},Gy={skin:'#f0c39c',hair:'#c9ccd6'},As={skin:'#efc39a',hair:'#17100e'};
X['seventy-six-fridges']={shell:'tower',shellc:'#3f8f9e',sky:'dawn',cast:{boss:{...As,shirt:'#e2453c'},w1:{...As,shirt:'#5a8bff'},w2:{...As,shirt:'#5a8bff',style:1},w3:{...As,shirt:'#5a8bff'},cus:{...As,shirt:'#ffb52e'}},
rooms:[
{items:[['fridge',560,{bad:1}],['fridge',730,{bad:1}],['fridge',900,{bad:1}],['hammer',345,{y:800,s:.9}],['p',170,'boss','point'],['p',470,'w1','scared',{s:.85,y:850}]],wall:'#cfe9e4'},
{items:[['window',200,{y:470}],['fridge',640,{bad:1,s:1.15}],['p',820,'cus','cross',{fl:-1,a:'walks in with'}],['p',330,'boss','think'],['sign',330,{y:360,t:'QINGDAO|1985',z:'walks in with'}],['x',640,{y:480,s:.7,a:'broken fridge'}]],wall:'#ffe3c2'},
{items:[...[110,270,430,590,750,910].map((x,i)=>['fridge',x,{y:560,s:.72,bad:1,a:'checks the stock'}]),...[110,270,430,590,750,910].map((x,i)=>['fridge',x,{y:855,s:.72,bad:1,a:'finds seventy-six'}])],wall:'#d9d2f7',nolamp:1},
{items:[['p',200,'w1','talk'],['p',430,'w2','talk'],['fridge',640,{bad:1}],['bubble',330,{y:470,w:480,t:'SELL THEM|CHEAP, TO US',a:'Sell them'}],['bars',850,{s:.55,v:[1],cs:['#ffb52e'],t:'2 YEARS|OF PAY',g:'A fridge costs'}]],wall:'#fff0b8'},
{items:[['p',260,'boss','think'],['fridge',700,{bad:1}],['bubble',560,{y:420,w:620,th:1,t:'76 TODAY|700 TOMORROW',a:"I'll get"}]],wall:'#dfe6f5'},
{items:[['fridge',480,{bad:1,br:'first swing',s:1.15}],['fridge',680,{bad:1,br:'they break every',s:1.1}],['fridge',870,{bad:1,br:'every one',r:-.12,s:1.1}],['p',150,'boss','lift'],['hammer',300,{y:760,sw:1}]],wall:'#ffd3d3',fx:[['dust','first swing','Three years']]},
{items:[['trophy',500,{y:800,s:1.7,a:'gold medal'}],['p',200,'w1','cheer'],['p',800,'w2','cheer',{fl:-1}],['calendar',500,{y:420,s:.9,t:'YEAR|1988',z:'gold medal'}]],wall:'#ffe3a8',fx:[['confetti','gold medal','Your standard']]},
{items:[['door',640,{h:520,t:'OUT',o:'What are you'}],['p',250,'boss','cross'],['fridge',430,{s:.9,c:'#5dff8f'}],['check',860,{y:560,r:80,a:'refuse to let'}]],wall:'#d5ecc8'}],
shots:[[0,0,1.05,500,470],['All faulty',0,1.3,730,560,'76 FRIDGES','ALL FAULTY'],['Go back a',1,1.05,470,460],['checks the stock',2,1.0,500,470],['The workers have',3,1.02,480,460],['But he thinks',4,1.02,500,450],['So he takes',5,1.05,470,480],['Then they break',5,1.0,560,480,'EVERY','SINGLE ONE'],['Three years later',6,1.02,500,470],['Your standard',-1,1.12],["It's what you",7,1.02,500,460],['What are you',7,1.15,560,470]],
shake:['first swing','break every one'],nums:[{a:'finds seventy-six',z:'The workers have',to:76,sub:'faulty'}],mood:[[0,'tense'],['Go back a','light'],['But he thinks','dark'],['So he takes','drive'],['Your standard','warm']],snd:[['first swing','slam'],['gold medal','cheer']],send:'SOMEONE WHO CARES|ABOUT GOOD WORK',end:6,cover:['HE SMASHED','76 FRIDGES','TO SAVE THE FACTORY',5,'every one'],key:0,bpm:104};

X['the-chatbot-that-promised']={shell:'phone',shellc:'#5a63c9',sky:'dusk',cast:{jake:{...E,shirt:'#38b6a5'},air:{...Wh,shirt:'#e2453c',style:1},judge:{...Gy,shirt:'#20263c'}},
rooms:[
{items:[['p',200,'air','shrug'],['robot',560,{s:1.15,d:'wave'}],['p',850,'jake','sad',{fl:-1}],['bubble',330,{y:380,w:420,t:'BLAME|THE CHATBOT',a:'Blame the chatbot'}]],wall:'#ffd3d3'},
{items:[['p',320,'jake','sadphone'],['photo',640,{y:560,s:1.2,rib:1}],['window',850,{y:470,n:1,rain:1}],['table',640]],wall:'#8f95bd'},
{items:[['phone',500,{h:640,t:'DISCOUNT|FOR MOURNING?||BUY NOW',c:'#eaf4ff'}],['robot',830,{s:.95,d:'wave'}],['p',160,'jake','phone'],['sign',820,{y:360,w:300,t:'90 DAYS',a:'ninety days'}]],wall:'#d9d2f7'},
{items:[['plane',560,{y:380,a:'bought the ticket'}],['p',220,'jake','phone',{acts:[['asked for his','point'],['airline said no','sad']]}],['paper',480,{y:800,s:.8,t:'SCREEN-|SHOT',a:'took a screenshot'}],['p',820,'air','cross',{fl:-1,a:'asked for his'}],['x',660,{y:640,s:.8,a:'airline said no'}]],wall:'#cfe9e4'},
{items:[['p',170,'jake','point'],['paper',370,{y:700,s:.9,t:'SCREEN-|SHOT'}],['p',860,'air','shrug',{fl:-1}],['robot',650,{s:.9}],['bubble',650,{y:380,w:480,t:'IT SPEAKS|FOR ITSELF',a:'responsible for its'}]],wall:'#ffe3c2'},
{items:[['lawyer',760,{s:1.15}],['p',500,'judge','talk',{y:760}],['counter',500,{c:'#7a4a2c',t:'TRIBUNAL'}],['p',160,'jake','stand',{acts:[['he won','cheer']]}]],wall:'#d9c7a8',fx:[['confetti','he won','The amount was']]},
{items:[['robot',330,{s:1.25}],['bubble',560,{y:400,w:640,t:'IF YOUR BOT SAYS IT|YOU SAID IT',a:'If your bot'}],['p',760,'air','think',{fl:-1}]],wall:'#fff0b8'},
{items:[['phone',330,{h:560,t:'WE PROMISE...||SAVED'}],['check',620,{y:560,r:110,a:'take a screenshot'}],['p',840,'jake','cheer',{fl:-1}]],wall:'#d5ecc8'}],
shots:[[0,0,1.05,480,460],['It was their',0,1.35,590,470],['His grandmother had',1,1.05,470,450],['So he asked',2,1.0,500,450],['He bought the',3,1.02,480,450],['He showed them',4,1.02,500,450],['So he took',5,1.02,480,460],['The amount was',-1,1.12],['If your bot',6,1.02,520,440],['So if a',7,1.02,500,460,'SCREENSHOT','EVERY PROMISE'],['And if you',6,1.2,420,500]],
nums:[{a:'Eight hundred and',z:'The amount was',to:812,pre:'CA$',sub:'he won'}],mood:[[0,'tense'],['His grandmother had','dark'],['So he asked','light'],['And the airline','tense'],['So he took','drive'],['The amount was','warm']],snd:[['airline said no','slam'],['he won','cheer']],send:'ANYONE WHO CALLS|CUSTOMER SERVICE',end:7,cover:['ITS CHATBOT WAS WRONG','THE AIRLINE','HAD TO PAY',0,'Blame the chatbot'],key:-1,bpm:98};

X['the-janitor-with-eight-million']={shell:'house',shellc:'#6d8f6a',roofc:'#8a4b3a',sky:'dawn',cast:{ron:{...Gy,shirt:'#5f7a4a'},law:{...Wh,shirt:'#20263c',style:1},fam:{...E,shirt:'#c25a9e'},doc:{...A,shirt:'#ffffff',style:3}},
rooms:[
{items:[['bigtable',560],['p',300,'law','read',{acts:[['eight million','scared']]}],['files',860,{s:.8}],['paper',620,{y:660,s:.8,t:'$8M',f:'#2fae5a',a:'eight million'}],['p',780,'fam','stand',{fl:-1,acts:[['Nobody knew','shrug']]}]],wall:'#ffe3c2'},
{items:[['car',660,{off:1}],['p',300,'ron','stand'],['sign',660,{y:420,w:300,t:'GAS',c:'#ff9a8a'}],['window',150,{y:430}]],wall:'#cfe9e4'},
{items:[['p',400,'ron','type'],['door',800,{t:'SCHOOL|HALL',s:.9}],['sign',360,{y:360,w:380,t:'17 YEARS',a:'seventeen more'}],['crate',620,{t:'MOP'}]],wall:'#d9d2f7'},
{items:[['p',330,'ron','read',{sit:1,y:830}],['chair',330,{s:1.15}],['news',760,{y:800,s:.95,h:'MARKET NEWS'}],['lamp',540]],wall:'#fff0b8'},
{items:[['tree',500,{s:.55,z:'He waited'}],['tree',500,{s:1.15,a:'He waited',z:'For decades'}],['tree',500,{s:2.0,a:'For decades'}],['p',180,'ron','calm'],['clock',850,{y:470,v:9,r:90}],['coins',820,{n:14,a:'For decades'}]],wall:'#d5ecc8',nolamp:1},
{items:[['heart',250,{y:520,s:1.1,a:'local hospital'}],['bed',300,{s:.8}],['shelf',760,{n:3,s:1.15}],['p',540,'doc','stand',{acts:[['local hospital','cheer']]}],['sign',250,{y:330,w:340,t:'$4.8M',c:'#5dff8f',a:'local hospital'}],['sign',760,{y:290,w:340,t:'$1.2M',c:'#5dff8f',a:'to the library'}]],wall:'#ffd3d3'},
{items:[['chart',500,{y:760,w:700,h:380,k:'crash',g:'Some shares go'}],['p',140,'ron','shrug',{s:.9}]],wall:'#dfe6f5'},
{items:[['p',300,'ron','calm'],['clock',680,{y:760,r:190,v:3}],['bubble',470,{y:330,w:420,t:'ONE MAN,|NOT A PROMISE',a:.05}]],wall:'#ffe3a8'}],
shots:[[0,0,1.05,480,470],['Nobody knew',0,1.3,680,520],['His name was',-1,1.1],['He worked at',1,1.02,500,460,'25 YEARS'],['Then he swept',2,1.02,480,460],['He held his',2,1.4,400,560],['But every day',3,1.02,500,460],['And then he',4,1.0,500,470],['He waited',4,1.0,500,450,'HE WAITED'],['When he died',5,1.0,500,450],['Now be careful',7,1.02,470,450],['Some shares go',6,1.02,500,470],['But look at',3,1.15,420,500],['Time was his',7,1.05,560,480,'TIME WAS','HIS REAL WAGE']],
nums:[{a:'eight million',z:'Nobody knew',to:8,pre:'$',post:' MILLION',sub:'nobody knew'}],mood:[[0,'tense'],['His name was','warm'],['And then he','light'],['When he died','warm'],['Now be careful','tense'],['But look at','warm']],snd:[['eight million','swell']],send:'SOMEONE WHO THINKS|THEY STARTED SMALL',end:4,cover:['THE JANITOR','$8 MILLION','NOBODY KNEW',0,'eight million'],key:2,bpm:84};

X['the-radio-that-didnt-fit']={shell:'shop',sign:'POCKET RADIO',shellc:'#e2453c',sky:'day',cast:{ak:{...As,shirt:'#ffffff'},en:{...As,shirt:'#5a8bff'},se:{...As,shirt:'#ffb52e'},kid:{...E,shirt:'#c25a9e',style:1}},
rooms:[
{items:[['shirt',620,{y:800,s:1.25}],['radio',700,{y:430,s:.95,to:[700,540,"didn't fit"]}],['p',220,'ak','point'],['x',690,{y:560,s:.6,a:'fit in a'}]],wall:'#ffe3c2'},
{items:[['table',620],['radio',620,{y:680,s:1.1,on:'tiny radio'}],['p',280,'en','cheer'],['p',870,'ak','stand',{fl:-1}],['sign',360,{y:340,w:380,t:'JAPAN, 1957',a:.05}]],wall:'#cfe9e4'},
{items:[['bubble',500,{y:520,w:640,t:'POCKETABLE',f:'#e2453c',a:'Pocketable'}],['p',220,'ak','talk'],['p',800,'en','cheer',{fl:-1}],['radio',500,{y:850,s:.9}]],wall:'#fff0b8'},
{items:[['shirt',560,{y:820,s:1.25}],['radio',655,{y:640,s:.95}],['p',190,'se','shrug'],['bubble',300,{y:360,w:380,t:'TOO BIG!',a:'too big'}],['p',900,'ak','think',{fl:-1,s:.95}]],wall:'#ffd3d3'},
{items:[['calendar',300,{y:640,s:1.4,t:'ONE MORE|YEAR?'}],['bubble',720,{y:620,w:420,t:'POCKETABLE'}],['x',720,{y:640,s:.8,a:'stop calling it'}],['p',500,'ak','think',{y:860}]],wall:'#d9d2f7'},
{items:[['shirt',560,{y:820,s:1.35,g:'they change the'}],['radio',655,{y:330,s:.85,to:[655,640,'slides right in']}],['p',180,'se','stand',{acts:[['slides right in','cheer']]}]],wall:'#ffe3a8',fx:[['sparks','slides right in','It sells more']]},
{items:[...[140,320,500,680,860].map((x,i)=>['radio',x,{y:600,s:.62,c:['#e2453c','#38b6a5','#ffb52e','#5a63c9','#c25a9e'][i],a:'It sells more'}]),...[140,320,500,680,860].map((x,i)=>['radio',x,{y:850,s:.62,c:['#5a63c9','#c25a9e','#e2453c','#38b6a5','#ffb52e'][i],a:'a hundred thousand',on:'small company It'}])],wall:'#d5ecc8',nolamp:1},
{items:[['radio',330,{y:850,s:1.2,on:'The radio really'}],['radio',620,{y:850,s:.85,a:'make the next',c:'#38b6a5'}],['radio',830,{y:850,s:.55,a:'one smaller',c:'#ffb52e'}],['p',130,'ak','cheer',{s:.9}],['check',330,{y:500,r:80,a:'The radio really'}]],wall:'#dfe6f5'}],
shots:[[0,0,1.05,520,450,"IT DIDN'T","FIT"],["It's 1957",1,1.02,500,460],['They want to',2,1.02,500,460],['Then somebody tries',3,1.02,500,450],['Only by a',3,1.45,640,520],['They could wait',4,1.02,500,460],['Instead they change',5,1.0,480,440,'THEY CHANGED','THE SHIRTS'],['It sells more',6,1.0,500,470],["It's a clever",-1,1.12],['The radio really',7,1.05,430,480],['So if yours',7,1.0,500,470,'GOOD ENOUGH','SHIP IT']],
nums:[{a:'a hundred thousand',z:'And that small',to:100000,post:'+',sub:'sold'}],mood:[[0,'tense'],["It's 1957",'light'],['Then somebody tries','tense'],['Instead they change','drive'],["It's a clever",'warm']],snd:[['slides right in','swell']],send:"SOMEONE WHO'S BEEN|ALMOST READY",end:5,cover:["IT DIDN'T FIT",'SO THEY CHANGED','THE SHIRTS',3,'too big'],key:1,bpm:112};

X['one-man-two-jobs']={shell:'castle',shellc:'#6d5fb0',sky:'storm',ground:'#3a3f55',cast:{nick:{...Wh,shirt:'#ffd23f'},boss:{...Gy,shirt:'#20263c'},b2:{...Wh,shirt:'#39405f',style:1}},
rooms:[
{items:[['vault',620,{s:1.35,c:'#8d97b8'}],['sign',620,{y:300,w:360,t:'SINCE 1762'}],['coin',270,{y:700,r:80,t:'£1',a:'one pound'}],['p',870,'nick','sad',{fl:-1,a:'one man had'}]],wall:'#8f95bd'},
{items:[['desk',340],['p',180,'nick','type'],['desk',800],['files',620,{s:.6}],['sign',340,{y:420,w:300,t:'TRADES',c:'#5dff8f',a:'made the trades'}],['sign',800,{y:420,w:300,t:'CHECKS',c:'#ff9a8a',a:'in charge of'}],['p',640,'nick','type',{fl:1,a:'in charge of'}]],wall:'#cfe9e4'},
{items:[['drawer',640,{s:1.35}],['p',250,'nick','scared'],['paper',640,{y:470,s:.75,t:'LOSS',f:'#b3122a',a:'small mistake',to:[640,700,'He hid it']}],['sign',640,{y:280,w:420,t:'88888',c:'#ff9a8a',a:'eight eight eight'}]],wall:'#454d85',dark:['He hid it',null]},
{items:[['chart',500,{y:800,w:760,h:440,k:'crash',g:'He traded to'}],['p',110,'nick','type',{s:.9}]],wall:'#dfe6f5'},
{items:[['p',260,'boss','cheer'],['p',740,'b2','cheer',{fl:-1}],['photo',500,{y:560,s:1.2,k:'#f0c39c'}],['trophy',500,{y:850,s:.9}],['sign',500,{y:250,w:420,t:'LONDON'}]],wall:'#ffe3a8'},
{items:[['house',250],['house',560,{c:'#d9d2f7'}],['house',850],['p',420,'nick','scared']],wall:'#ffd3d3',fx:[['dust','an earthquake hit','He bet even']]},
{items:[['desk',560],['stool',330],['paper',560,{y:640,s:.85,t:"I'M|SORRY",a:"I'm sorry"}],['door',870,{h:440,o:'He left a',lit:1}],['window',180,{y:470,n:1,rain:1}]],wall:'#5b63a0',dark:['pounds was gone',null]},
{items:[['p',230,'b2','write'],['p',780,'boss','read',{fl:-1}],['coins',420,{n:14}],['files',620,{s:.55}],['sign',250,{y:330,w:320,t:'SPENDS',c:'#5dff8f'}],['sign',770,{y:330,w:320,t:'CHECKS',c:'#ffd23f'}]],wall:'#d5ecc8'}],
shots:[[0,0,1.05,520,460,'SOLD FOR','£1'],['His name was',-1,1.12],['He made the',1,1.0,500,460],['Two jobs',1,1.0,500,440,'TWO JOBS','ONE MAN'],['Then a small',2,1.05,480,450],['in a secret',2,1.25,620,440],['He traded to',3,1.02,500,460],['And in London',4,1.02,500,450],['In January 1995',5,1.02,520,470],['By the end',3,1.2,560,480],['He left a',6,1.05,540,460],['A loss you',2,1.1,560,450,"IT DOESN'T","GET SMALLER"],['So never let',7,1.0,500,450]],
shake:['an earthquake hit'],
nums:[{a:'Two million',z:'Then twenty-three',to:2,pre:'£',post:'M',sub:'hidden loss'},{a:'Then twenty-three',z:'Then two hundred',from:2,to:23,pre:'£',post:'M',sub:'hidden loss'},{a:'Then two hundred',z:'And in London',from:23,to:208,pre:'£',post:'M',sub:'hidden loss'},{a:'eight hundred and',z:'He left a',from:208,to:827,pre:'£',post:'M',c:'#ff6b5e',sub:'gone'}],
mood:[[0,'dark'],['His name was','light'],['Then a small','tense'],['He traded to','drive'],['He left a','dark'],['So never let','warm']],snd:[['an earthquake hit','slam'],["I'm sorry",'gong']],send:'SOMEONE IN BUSINESS|WITH FRIENDS',end:7,cover:['ONE MAN BROKE','A 233-YEAR','OLD BANK',0,'one man had'],key:-2,bpm:106};

X['ten-books-nobody-wrote']={shell:'book',shellc:'#c0392b',sky:'day',cast:{rd:{...A,shirt:'#38b6a5',style:1},wr:{...E,shirt:'#5a8bff'},sh:{...Bk,shirt:'#ffb52e'}},
rooms:[
{items:[['news',500,{y:850,s:1.5,h:'SUMMER BOOKS',t:'15 GREAT|READS'}],['p',130,'rd','cheer',{s:.9}],['x',500,{y:680,s:1.1,a:'did not exist'}]],wall:'#ffe3c2'},
{items:[['sofa',430],['p',430,'rd','read',{sit:1,y:800}],['window',820,{y:470}],['calendar',150,{y:480,s:.8,t:'MAY|2025'}],['lamp',780]],wall:'#fff0b8'},
{items:[['shelf',500,{n:4,s:1.35}],['p',180,'rd','point'],['p',850,'sh','shrug',{fl:-1}],['bubble',780,{y:330,w:380,t:'NEVER|HEARD OF IT',a:'nothing to find'}]],wall:'#d9d2f7'},
{items:[['desk',420],['p',220,'wr','type'],['robot',790,{s:1.1,d:'work'}],['bubble',560,{y:380,w:480,t:'GIVE ME|15 BOOKS',a:'had asked AI'}]],wall:'#cfe9e4'},
{items:[['robot',200,{s:1,d:'wave'}],['book',430,{s:1.1,t:'REAL|NAME',c:'#38b6a5',a:'real names'}],['book',650,{s:1.1,t:'FAKE|BOOK',a:'invented the books'}],['book',860,{s:1.1,t:'FAKE|BOOK',c:'#5a63c9',a:'invented the books'}]],wall:'#ffd3d3'},
{items:[['p',500,'wr','sad'],['bubble',500,{y:380,w:520,t:"IT'S ON ME|100%",a:"it's on me"}],['chair',800,{fl:-1}],['x',200,{y:620,s:.7,a:"didn't check"}]],wall:'#8f95bd'},
{items:[['sign',290,{y:420,w:400,t:'REAL NAME',c:'#5dff8f'}],['check',290,{y:760,r:110}],['sign',720,{y:420,w:400,t:'THE REST',c:'#ff9a8a',a:'we stop checking'}],['bubble',720,{y:780,w:300,t:'???',a:'we stop checking'}]],wall:'#dfe6f5'},
{items:[['list',620,{y:820,w:520,g:'Every name',d:.62,ck:1,t:'EVERY NAME|EVERY NUMBER|EVERY QUOTE'}],['p',200,'rd','phone',{acts:[['Two minutes','cheer']]}],['clock',850,{y:400,r:80,v:3,a:'Two minutes'}]],wall:'#d5ecc8'}],
shots:[[0,0,1.0,500,470],['Ten of them',0,1.15,500,520],["It's May",1,1.02,480,460],['A new novel',1,1.3,430,520],['So some people',2,1.0,500,450],['Because she never',2,1.25,600,440],['So who did',3,1.02,500,460],['It gave him',4,1.0,520,480],["And he didn't",5,1.02,480,450],["Here's why it",6,1.0,500,470],["AI doesn't know",4,1.25,300,520,'IT WRITES WHAT','SOUNDS RIGHT'],['So before you',7,1.0,520,460,'SEARCH IT','FIRST']],
nums:[{a:'Ten of them',z:"It's May",to:10,post:' OF 15',c:'#ff6b5e',sub:'did not exist'}],mood:[[0,'tense'],["It's May",'light'],['So who did','tense'],["And he didn't",'dark'],["Here's why it",'light'],['So before you','drive']],snd:[['did not exist','slam']],send:'SOMEONE WHO|COPIES AND PASTES',end:7,cover:['15 SUMMER BOOKS','10 WERE FAKE','AI WROTE THE LIST',0,'did not exist'],key:0,bpm:100};

X['the-move-nobody-understood']={shell:'theatre',shellc:'#3a3f8a',sky:'night',cast:{lee:{...As,shirt:'#ffffff'},c1:{...Wh,shirt:'#5a8bff'},c2:{...As,shirt:'#c25a9e',style:1}},
rooms:[
{items:[['goboard',500,{y:800,s:1.15,ma:'makes a move'}],['robot',870,{s:.95,d:'work',fl:-1}],['p',140,'lee','think',{s:.95}]],wall:'#d9d2f7'},
{items:[['tv',500,{y:470,s:1,t:'MISTAKE?'}],['bigtable',500],['p',260,'c1','shrug',{y:830}],['p',740,'c2','scared',{fl:-1,y:830}]],wall:'#ffd3d3'},
{items:[['flag',160,{c:'#ffffff',t:'SEOUL'}],['p',400,'lee','calm'],['robot',760,{s:1.2}],['sign',580,{y:330,w:420,t:'LEE vs MACHINE'}],['bubble',400,{y:470,w:360,t:'5-0,|MAYBE 4-1',a:"he'll win"}]],wall:'#cfe9e4'},
{items:[['goboard',560,{y:830,s:1.3,ma:'puts a stone',n:20}],['robot',150,{s:.9,d:'work'}]],wall:'#ffe3a8',fx:[['sparks','It was beautiful','He loses three']]},
{items:[['p',500,'lee','sad',{sit:1,y:830}],['stool',500],['x',220,{y:560,s:.7,a:'He loses three'}],['x',500,{y:360,s:.7,a:'games in a'}],['x',780,{y:560,s:.7,a:'The match is'}]],wall:'#5b63a0',dark:['The match is',null]},
{items:[['goboard',500,{y:830,s:1.25,ma:'he finds a',mc:'#fff',n:22}],['p',130,'lee','point',{s:.95,acts:[['And he wins','cheer']]}],['robot',890,{s:.85,fl:-1}]],wall:'#d5ecc8',fx:[['confetti','And he wins','The final score']]},
{items:[['crowd',500,{n:11,y:850}],['p',500,'lee','cheer',{y:620}],['trophy',820,{y:560,s:.8}]],wall:'#ffe3c2',nolamp:1},
{items:[['robot',250,{s:1.05,d:'wave'}],['goboard',540,{y:700,s:.7,ma:'You still have',mc:'#fff'}],['table',540,{s:1.1}],['p',830,'lee','point',{fl:-1}]],wall:'#fff0b8'}],
shots:[[0,0,1.05,500,470],['and the experts',1,1.02,500,450],['The champion stares',0,1.3,300,500],["It's Seoul",2,1.02,520,450],["Before the match",2,1.25,420,460],['He loses the',-1,1.12],['Then in game',3,1.02,520,460,'MOVE 37'],["It wasn't a",3,1.35,560,500],['He loses three',4,1.02,500,450],['But he comes',5,1.02,500,460],['And on move',5,1.25,520,470,'MOVE 78'],['The final score',6,1.0,500,480],['AI can show',7,1.02,520,460],['You still have',7,1.25,660,470,'MAKE','YOUR OWN']],
nums:[{a:'One in ten',z:'And slowly',to:10000,pre:'1 IN ',d:.8,sub:'chance'},{a:'One in ten#2',z:'And he wins',to:10000,pre:'1 IN ',d:.6,sub:'chance'}],mood:[[0,'tense'],["It's Seoul",'light'],['Then in game','tense'],['He loses three','dark'],['But he comes','drive'],['The final score','warm']],snd:[['puts a stone','gong'],['And he wins','cheer']],send:'SOMEONE WHO THINKS|IT IS OVER',end:7,cover:['THEY CALLED IT','A MISTAKE','MOVE 37',0,'makes a move'],key:-1,bpm:96};

X['shares-for-a-penny']={shell:'stadium',shellc:'#39405f',sky:'red',ground:'#3a2440',cast:{tr:{...A,shirt:'#ffb52e'},t2:{...E,shirt:'#5a8bff'},t3:{...Bk,shirt:'#38b6a5',style:3},t4:{...Wh,shirt:'#c25a9e',style:1}},
rooms:[
{items:[['chart',560,{y:800,w:700,h:440,k:'crash',g:.2,d:1.6}],['p',130,'tr','scared',{s:.95}],['coin',850,{y:420,r:80,t:'1¢',a:'one penny'}]],wall:'#8f95bd'},
{items:[['p',250,'t4','shrug'],['door',640,{h:500,t:'COMPANY',c:'#38b6a5'}],['check',850,{y:560,r:70,a:'No scandal'}],['plant',420,{s:.8}]],wall:'#d5ecc8'},
{items:[['calendar',200,{y:520,t:'6 MAY|2010'}],['rack',640,{s:1.05}],['rack',860,{s:1.05,i:7}],['p',400,'tr','type'],['sign',620,{y:300,w:520,t:'SELL $4.1 BILLION',c:'#ff9a8a',a:'to sell four'}]],wall:'#dfe6f5'},
{items:[['p',200,'t2','stand',{to:[-150,null,'Then they vanish'],mv:'run',acts:[['The buyers step','scared']]}],['p',500,'t3','stand',{to:[1200,null,'Then they vanish'],mv:'run',acts:[['The buyers step','scared']]}],['p',800,'t4','stand',{to:[1250,null,'Then they vanish'],mv:'run',acts:[['The buyers step','scared']]}],['sign',500,{y:300,w:360,t:'BUYERS'}]],wall:'#ffe3c2',dark:['the prices fall',null]},
{items:[['boulder',300,{y:650,t:'$40'}],['coin',300,{y:830,r:44,t:'1¢',a:'trade for a'}],['bars',760,{s:.95,v:[1],cs:['#ff6b5e'],t:'$100,000',g:'Others for a'}]],wall:'#ffd3d3'},
{items:[['chart',500,{y:800,w:760,h:440,k:'up',g:'most of it',d:1.2}],['clock',140,{y:440,r:80,v:6}]],wall:'#cfe9e4'},
{items:[['p',480,'tr','sad'],['phone',760,{h:480,t:'SELL||SOLD'}],['paper',210,{y:640,t:'CANCELLED',f:'#b3122a',a:'trades were cancelled'}]],wall:'#5b63a0'},
{items:[['p',200,'t2','point'],['note',500,{y:640,s:1.1}],['p',800,'t3','point',{fl:-1,a:'somebody is there'}],['sign',500,{y:330,w:560,t:'SELLER NEEDS BUYER',a:'somebody is there'}]],wall:'#fff0b8'},
{items:[['door',700,{h:520,t:'EXIT',c:'#2fae5a',o:'know your exit',lit:1}],['p',300,'tr','calm',{acts:[['know your exit','point']]}]],wall:'#d9d2f7'},
{items:[['shelf',260],['lamp',560],['plant',800,{s:1.2}]],wall:'#cfd6ea'}],
shots:[[0,0,1.05,520,460,'ONE PENNY'],['Minutes ago',0,1.2,600,480],['Nothing had happened',1,1.02,500,460],["It's the sixth",2,1.02,480,450],['The buyers step',3,1.02,500,470],['In a few',-1,1.12],['Some shares trade',4,1.02,500,470],['And then about',5,1.02,500,460],['The craziest trades',6,1.02,480,470],["Here's the lesson",7,1.02,500,450],['And your stop',7,1.25,500,440,'AN ORDER,','NOT A PROMISE'],['So know your',8,1.05,560,460]],
shake:['the prices fall'],nums:[{a:'one trillion dollars',z:'Some shares trade',to:1,pre:'$',post:' TRILLION',c:'#ff6b5e',d:.5,sub:'gone in minutes'}],mood:[[0,'dark'],['Nothing had happened','light'],["It's the sixth",'tense'],['The buyers step','drive'],['And then about','light'],["Here's the lesson",'warm']],snd:[['the prices fall','slam']],send:'A TRADER WHO|NEEDS THIS',end:8,cover:['A $40 SHARE','SOLD FOR 1¢','IT TOOK MINUTES',0,'one penny'],key:-1,bpm:110};

X['the-ten-year-bet']={shell:'house',shellc:'#8a6d4a',roofc:'#2f6f5f',sky:'dusk',cast:{wb:{...Gy,shirt:'#5a63c9'},e1:{...Wh,shirt:'#20263c'},e2:{...A,shirt:'#39405f',style:1},g1:{...Bk,shirt:'#ffd23f',style:1,s:.8},g2:{...E,shirt:'#c25a9e',style:3,s:.8}},
rooms:[
{items:[['p',250,'wb','calm',{sit:1,y:830}],['chair',250,{s:1.15}],['chart',680,{y:800,w:560,h:400,k:'crash',g:.2,d:1.8}]],wall:'#ffd3d3'},
{items:[['p',200,'wb','talk'],['p',820,'e1','cross',{fl:-1}],['bigtable',500],['note',500,{y:656,s:1.0,t:'$1M'}],['sign',500,{y:330,w:460,t:'10 YEARS',a:'Ten years'}]],wall:'#ffe3c2'},
{items:[['crate',230,{s:1.3,t:'1 FUND'}],['sign',230,{y:420,w:330,t:'500|COMPANIES',a:'five hundred big'}],...[480,600,720,840,940].map((x,i)=>['files',x,{s:.33,a:'picks five funds'}]),['p',700,'e2','point',{y:640,s:.8,a:'One firm says'}],['table',700,{y:850,s:1.1}]],wall:'#cfe9e4'},
{items:[['bars',500,{s:1.0,v:[.95,.6],cs:['#ff6b5e','#ffb52e'],t:'HIS: -37%||THEIRS: -24%',g:'His simple fund'}],['p',110,'wb','calm',{s:.85}]],wall:'#5b63a0',dark:['The crash',"His simple fund"]},
{items:[['p',400,'wb','read',{sit:1,y:830}],['chair',400,{s:1.15}],['clock',760,{y:640,r:150,v:9}],['lamp',160]],wall:'#fff0b8'},
{items:[['stairs',620,{n:7}],['p',330,'e1','limp',{y:650,s:.75}],['p',800,'wb','walk',{y:370,s:.75}],['coins',200,{n:11}],['sign',220,{y:420,w:280,t:'FEES',c:'#ff9a8a',a:'charge a lot'}]],wall:'#d9d2f7',nolamp:1},
{items:[['bars',500,{s:1.0,v:[.29,1],cs:['#ffb52e','#5dff8f'],t:'EXPERTS|+36%||SIMPLE|+125%',g:'about thirty-six'}]],wall:'#dfe6f5'},
{items:[['p',250,'g1','cheer'],['p',750,'g2','cheer',{fl:-1}],['sign',500,{y:420,w:460,t:'$2.2 MILLION',c:'#5dff8f'}],['heart',500,{y:800,s:1.3}]],wall:'#ffe3a8',fx:[['confetti','The charity got','Nobody can promise']]},
{items:[['p',250,'wb','point'],['paper',620,{y:800,s:1.35,t:'YOUR|FEES?'}]],wall:'#d5ecc8'},
{items:[['shelf',260],['lamp',560],['plant',800,{s:1.2}]],wall:'#cfd6ea'}],
shots:[[0,0,1.05,480,470,'LOSING'],["Here's the bet",1,1.02,500,450],['He says a',2,1.0,480,460],['Ten years One',1,1.15,500,430],['One firm says',2,1.05,640,480],['Year one is',3,1.0,500,450],['It looks finished',4,1.02,520,470],['He waits',4,1.3,420,520,'HE WAITS'],['Then the years',5,1.0,520,430],['After ten years',6,1.0,500,450],['The charity got',7,1.0,500,460],['Nobody can promise',-1,1.12],['But fees are',5,1.2,300,500],['So check one',8,1.02,470,470,'WHAT ARE YOU','PAYING?']],
nums:[],mood:[[0,'tense'],["Here's the bet",'light'],['Year one is','dark'],['Then the years','drive'],['The charity got','warm']],snd:[['The crash','slam'],['The charity got','cheer']],send:'SOMEONE WHO LIKES|COMPLICATED PLANS',end:7,cover:['BUFFETT BET','$1 MILLION','AGAINST THE EXPERTS',6,'A hundred and'],key:0,bpm:102};

X['the-boss-who-cut-his-pay']={shell:'tower',shellc:'#c25a5a',sky:'dawn',cast:{bo:{...As,shirt:'#20263c'},d1:{...As,shirt:'#5a8bff'},d2:{...As,shirt:'#38b6a5',style:1},d3:{...As,shirt:'#ffb52e'},kid:{...E,shirt:'#c25a9e',s:.7}},
rooms:[
{items:[['p',220,'bo','calm'],['coins',480,{n:22,z:'In half'}],['coins',480,{n:11,a:'In half'}],['chart',760,{y:800,w:400,h:340,k:'down',g:.2}],['sign',480,{y:360,w:320,t:'MY PAY'}]],wall:'#dfe6f5'},
{items:[['shelf',250,{n:3}],['console',600,{y:640,s:1.1,t:'2014'}],['counter',600,{t:'UNSOLD'}],['p',900,'d3','sad',{fl:-1,s:.9}]],wall:'#ffd3d3'},
{items:[['p',180,'d1','scared'],['p',400,'d2','scared'],['p',620,'d3','scared'],['door',860,{t:'BOSS'}],['bubble',400,{y:360,w:480,t:"WHO'S|NEXT?",a:"Who's losing"}]],wall:'#8f95bd'},
{items:[['p',240,'bo','talk'],['bubble',560,{y:420,w:640,t:"SCARED PEOPLE|CAN'T MAKE|GREAT GAMES",a:'People who are'}],['p',800,'d2','think',{fl:-1}]],wall:'#fff0b8'},
{items:[['bars',500,{s:.95,v:[.5,.75,1],cs:['#e2453c','#ffb52e','#5dff8f'],t:'BOSS|HALF||LEADERS|-20 TO 30%||TEAMS|SAFE',g:'So he takes'}]],wall:'#cfe9e4'},
{items:[['desk',260],['p',140,'d1','type',{s:.95}],['desk',640],['p',520,'d2','type',{s:.95}],['p',870,'d3','cheer',{fl:-1}],['window',500,{y:380,n:1}]],wall:'#ffe3a8'},
{items:[['photo',500,{y:560,s:1.4,k:'#efc39a',h:'#17100e',rib:1}],['table',500],['lamp',230],['plant',800]],wall:'#5b63a0'},
{items:[['console',500,{y:560,s:1.6,t:'2017',a:'launched the Switch'}],['p',200,'kid','cheer'],['p',800,'d2','cheer',{fl:-1}],['p',500,'d1','cheer',{y:850}]],wall:'#d5ecc8',fx:[['confetti','launched the Switch','One pay cut']]},
{items:[['p',260,'d1','cheer'],['p',500,'bo','hug'],['p',740,'d2','cheer',{fl:-1}],['heart',500,{y:400,s:1,a:"We're in this"}]],wall:'#ffe3c2'},
{items:[['p',500,'bo','think'],['bubble',500,{y:380,w:560,t:'WHO PAYS|FIRST?',a:'who pays first'}]],wall:'#d9d2f7'}],
shots:[[0,0,1.05,480,460],['In half',0,1.3,440,500,'IN HALF'],["It's January",1,1.02,520,460],['And everyone is',2,1.02,480,450],['But the president',3,1.02,500,450],['So he takes',4,1.0,500,450],['And the teams',5,1.0,500,470],['He died in',6,1.05,500,470],['In 2017',7,1.02,500,460],['One pay cut',-1,1.12],['But it told',8,1.02,500,460,"WE'RE IN THIS",'TOGETHER'],['When things go',9,1.05,500,440]],
nums:[],mood:[[0,'tense'],["It's January",'dark'],['But the president','light'],['So he takes','drive'],['He died in','dark'],['In 2017','drive'],['One pay cut','warm']],snd:[['launched the Switch','cheer']],send:'A LEADER|WHO GOES FIRST',end:8,cover:['SALES FELL','THE BOSS CUT','HIS OWN PAY',0,'In half'],key:1,bpm:98};
