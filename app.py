import streamlit as st
import random

st.set_page_config(page_title="Once Upon AI ✨ Kids Story Generator", page_icon="📖", layout="centered")


# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;900&display=swap');
html,body,[class*="css"]{font-family:'Nunito',sans-serif;}
.stApp{background:linear-gradient(135deg,#e0f7fa 0%,#ede7f6 50%,#fff9c4 100%);min-height:100vh;}
#MainMenu,footer,header{visibility:hidden;}
.hero{background:linear-gradient(120deg,#b3e5fc 0%,#ce93d8 50%,#fff59d 100%);border-radius:28px;
  padding:2.4rem 2rem 2rem;text-align:center;box-shadow:0 8px 40px rgba(100,80,200,.18);
  margin-bottom:2rem;animation:fadeIn .8s ease;}
.hero h1{font-size:3rem;font-weight:900;color:#4a148c;margin:0 0 .4rem;
  text-shadow:2px 3px 0px rgba(255,255,255,.6);letter-spacing:-1px;}
.hero .tagline{font-size:1.15rem;color:#5c35a0;margin:0;font-weight:600;}
.form-card{background:rgba(255,255,255,0.78);backdrop-filter:blur(12px);border-radius:22px;
  padding:1.8rem 2rem 1.4rem;box-shadow:0 4px 28px rgba(100,80,200,.12);
  margin-bottom:1.6rem;border:1.5px solid rgba(171,71,188,.15);}
.story-card{background:linear-gradient(145deg,#ffffff 0%,#f3e5f5 100%);border-radius:24px;
  padding:2.2rem 2.4rem;box-shadow:0 8px 36px rgba(100,80,200,.2);margin-top:1.6rem;
  border-left:7px solid #ab47bc;animation:slideUp .5s ease;}
.story-title{font-size:1.7rem;font-weight:900;color:#6a1b9a;margin-bottom:1rem;line-height:1.3;}
.story-body{font-size:1.1rem;line-height:1.95;color:#37474f;white-space:pre-wrap;}
.moral-box{background:linear-gradient(90deg,#fff9c4,#fffde7);border-radius:16px;
  padding:1rem 1.4rem;margin-top:1.4rem;border-left:6px solid #f9a825;
  font-size:1.08rem;font-weight:800;color:#e65100;box-shadow:0 2px 12px rgba(249,168,37,.2);}
div.stButton>button{background:linear-gradient(90deg,#ab47bc,#7e57c2);color:white!important;
  border:none;border-radius:50px;padding:.7rem 2.4rem;font-size:1.05rem;font-weight:800;
  font-family:'Nunito',sans-serif;cursor:pointer;transition:transform .15s,box-shadow .15s;
  box-shadow:0 4px 18px rgba(126,87,194,.45);width:100%;}
div.stButton>button:hover{transform:translateY(-3px);box-shadow:0 8px 24px rgba(126,87,194,.6);}
label{font-weight:700!important;color:#4a148c!important;}
hr{border:none;border-top:2px dashed #ce93d8;margin:1.2rem 0;}
.footer{text-align:center;padding:1.6rem 0 .8rem;font-size:.95rem;color:#7b5ea7;font-weight:700;}
.secret{font-size:.45rem;color:rgba(180,180,200,0.18);text-align:center;margin-top:.2rem;user-select:none;}
@keyframes fadeIn{from{opacity:0;transform:translateY(-12px)}to{opacity:1;transform:translateY(0)}}
@keyframes slideUp{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
</style>
""", unsafe_allow_html=True)

# ── Story Data ────────────────────────────────────────────────────────────────
STORIES = {
    ("Animals","Kindness","Funny"): {
        "title": "The Giggling Elephant Who Shared Her Peanuts 🐘",
        "body": (
            "Ella the elephant had the biggest bag of peanuts in the whole jungle. "
            "She loved them SO much that she hid them under a giant leaf and sat on it — "
            "which made a very loud CRUNCH sound every time she moved! 🥜\n\n"
            "One afternoon, little Milo the mouse came by with a rumbling tummy. "
            "'Please, Ella,' he squeaked, 'could I have just one tiny peanut?' "
            "Ella looked at her bag, then at Milo's big sad eyes, and burst out laughing. "
            "'One? Take a whole handful!' she said, tossing peanuts into the air like confetti. 🎉\n\n"
            "Soon every animal in the jungle came running — not for peanuts, but because "
            "Ella's laughter was so contagious that nobody could stay grumpy. "
            "They all shared the peanuts, told jokes, and danced until the stars came out. ⭐"
        ),
        "moral": "🌟 Moral: Being kind and sharing what you have fills your heart with more joy than any peanut ever could!"
    },
    ("Animals","Kindness","Adventurous"): {
        "title": "Pip the Brave Rabbit and the Lost Baby Bird 🐰",
        "body": (
            "Deep in Whispering Wood, a tiny rabbit named Pip heard a soft cry coming from the tall oak tree. "
            "A baby bird had fallen from its nest high above! 🐦\n\n"
            "Pip looked up. The nest was very, very high. Her little legs trembled. "
            "But she took a deep breath and began to climb — up the roots, along the branches, "
            "higher and higher until the whole forest looked like a green carpet below her.\n\n"
            "With gentle paws, Pip lifted the baby bird and placed it safely back in its nest. "
            "The mother bird sang the sweetest song Pip had ever heard. "
            "All the animals below cheered! 🎶\n\n"
            "Pip climbed back down, her heart pounding with pride. "
            "She had been scared, but kindness had made her brave."
        ),
        "moral": "🌟 Moral: Kindness gives us the courage to do things we never thought we could!"
    },
    ("Animals","Kindness","Calm"): {
        "title": "The Quiet Fox Who Warmed the Forest 🦊",
        "body": (
            "On a cold winter evening, Finn the fox found an old tortoise shivering by the frozen pond. "
            "'I cannot find my way home,' the tortoise said softly. 🐢\n\n"
            "Finn sat beside him without a word and shared his warm, fluffy tail like a blanket. "
            "They sat together watching snowflakes fall, one by one, in perfect silence.\n\n"
            "When morning came, Finn gently guided the tortoise home through the snowy path. "
            "The tortoise smiled and said, 'You never asked for anything in return.' "
            "Finn simply replied, 'I never needed to.' 🌨️\n\n"
            "That winter, every animal in the forest remembered the quiet fox "
            "who warmed the coldest night with nothing but kindness."
        ),
        "moral": "🌟 Moral: The quietest acts of kindness often leave the warmest memories."
    },
    ("Animals","Honesty","Funny"): {
        "title": "The Parrot Who Could Not Stop Telling the Truth 🦜",
        "body": (
            "Polly the parrot had a very special talent — she could only ever tell the truth, "
            "and she told it VERY loudly. 📢\n\n"
            "When the lion said his mane looked magnificent, Polly squawked: "
            "'IT LOOKS LIKE A MOP!' The lion gasped. The whole jungle giggled.\n\n"
            "When the hippo said she was the best singer, Polly shrieked: "
            "'YOU SOUND LIKE A FOGHORN!' The hippo turned pink. Everyone laughed even harder.\n\n"
            "At first the animals were annoyed. But then they realised — "
            "Polly's honesty helped the lion fix his mane and helped the hippo take singing lessons. "
            "Soon she was the most popular bird in the jungle! 🎤\n\n"
            "'Honesty is the best policy,' Polly squawked proudly. 'EVEN WHEN IT IS LOUD!'"
        ),
        "moral": "🌟 Moral: Telling the truth, even when it is hard, always helps in the end!"
    },
    ("Animals","Honesty","Adventurous"): {
        "title": "Milo the Mouse and the Missing Golden Acorn 🐭",
        "body": (
            "The Great Forest Games were about to begin, and the prize was a shiny golden acorn. "
            "Milo the mouse wanted it more than anything. 🏆\n\n"
            "During the race, Milo found a shortcut through the old hollow log. "
            "He could win easily — but no one would know if he cheated.\n\n"
            "Milo stopped. His heart thumped. He thought of his friends who had trained so hard. "
            "He stepped back onto the real path and ran with all his might.\n\n"
            "He came in second place. The winner, a young squirrel, shook his paw warmly. "
            "That evening, the forest elder gave Milo a special silver acorn — "
            "'For the bravest choice made today,' she said with a smile. 🌟\n\n"
            "Milo realised the silver acorn felt heavier and more precious than gold ever could."
        ),
        "moral": "🌟 Moral: Choosing honesty over shortcuts is always the true victory!"
    },
    ("Animals","Sharing","Funny"): {
        "title": "The Bear Who Sat on All the Berries 🐻",
        "body": (
            "Bruno the bear found the biggest pile of berries in the whole forest. "
            "'MINE!' he roared, and sat right on top of them so nobody could take any. 🫐\n\n"
            "But sitting on berries is not as comfortable as it sounds. "
            "Bruno wriggled. He squirmed. He made the most extraordinary faces. "
            "The other animals tried very hard not to laugh — and failed completely.\n\n"
            "Finally, a tiny hedgehog named Hattie said, 'Bruno, if you share the berries, "
            "you could actually EAT them instead of sitting on them.' 🦔\n\n"
            "Bruno looked down at his very purple bottom and burst out laughing. "
            "He shared every single berry, and they all agreed — "
            "berries taste much better when eaten with friends."
        ),
        "moral": "🌟 Moral: Sharing is always sweeter than keeping everything to yourself!"
    },
    ("Animals","Sharing","Calm"): {
        "title": "The Little Deer and the Last Apple 🦌",
        "body": (
            "On a golden autumn afternoon, Daisy the deer found the very last apple on the old tree. "
            "It was perfectly round, perfectly red, and smelled absolutely wonderful. 🍎\n\n"
            "Just as she was about to take a bite, she noticed old Tortoise watching from the shade, "
            "too slow to have found any food that day.\n\n"
            "Daisy walked over quietly and placed the apple in front of him. "
            "'Please,' she said softly, 'you need it more today.'\n\n"
            "Tortoise smiled the slowest, warmest smile. He split the apple in two "
            "and handed half back to Daisy. They ate together as the leaves fell around them. 🍂\n\n"
            "That evening, Daisy felt fuller than she ever had from a whole apple alone."
        ),
        "moral": "🌟 Moral: Sharing what you have, even when it is little, fills your heart completely."
    },
    ("Animals","Courage","Adventurous"): {
        "title": "Ella the Elephant and the Roaring River 🐘",
        "body": (
            "The village animals needed water, but the only path to the river "
            "crossed a rickety old bridge above a roaring waterfall. 🌊\n\n"
            "Every animal was too scared to cross — except Ella. "
            "Her knees wobbled. Her trunk trembled. But she thought of the thirsty little ones "
            "waiting back in the village.\n\n"
            "One careful step at a time, Ella crossed the bridge. "
            "The wood creaked and groaned, but it held. "
            "She filled the great clay pots with cool, clear water and carried them back safely.\n\n"
            "That night, as the little animals drank, they looked at Ella with shining eyes. "
            "'Were you scared?' asked a small rabbit. "
            "'Very,' said Ella. 'But I went anyway.' 💧"
        ),
        "moral": "🌟 Moral: Courage is not the absence of fear — it is choosing to act despite it!"
    },
    ("Animals","Courage","Funny"): {
        "title": "The Tiny Mouse Who Scared the Big Cat 🐭",
        "body": (
            "Everyone in the barn was terrified of the big orange cat named Captain Whiskers. "
            "Everyone except Milo the mouse, who was too short to see how scary he was. 😄\n\n"
            "One day Captain Whiskers cornered all the animals in the corner. "
            "Milo marched right up, puffed out his tiny chest, and squeaked as loudly as he could: "
            "'BOO!'\n\n"
            "Captain Whiskers was so surprised by the tiny squeak that he leapt three feet in the air, "
            "knocked over a bucket of oats, and ran straight into the haystack. 🌾\n\n"
            "The barn erupted in laughter. Captain Whiskers peeked out from the hay, "
            "looked at the tiny mouse, and started laughing too.\n\n"
            "From that day on, Milo was known as the bravest mouse in the whole farm."
        ),
        "moral": "🌟 Moral: Courage comes in all sizes — even the tiniest heart can be the bravest!"
    },
    ("Animals","Hard Work","Adventurous"): {
        "title": "The Little Ant Who Built a Mountain 🐜",
        "body": (
            "Every morning while the other insects slept, Arlo the ant was already working. "
            "Grain by grain, he carried sand to build his home. 🏔️\n\n"
            "The grasshopper laughed. 'Why work so hard? Summer is for playing!' "
            "Arlo smiled and kept going.\n\n"
            "When the great storm came, the grasshopper's flimsy shelter blew away in seconds. "
            "But Arlo's home — built grain by grain, day by day — stood perfectly still. "
            "He welcomed the grasshopper inside without a single 'I told you so.' 🌧️\n\n"
            "As they sat warm and dry, the grasshopper looked around at the strong walls "
            "and said quietly, 'I think I would like to learn how to build.' "
            "Arlo handed him a grain of sand. 'Start with one,' he said."
        ),
        "moral": "🌟 Moral: Hard work done patiently, one small step at a time, builds something that lasts forever!"
    },
    ("Space","Kindness","Adventurous"): {
        "title": "Leo and the Lonely Planet 🚀",
        "body": (
            "Astronaut Leo was zooming through the galaxy when his radar beeped. "
            "A small grey planet was sending a signal — not a distress call, just a soft, sad hum. 🪐\n\n"
            "Leo landed his rocket and found the planet completely empty. "
            "No trees, no colour, no life — just grey dust as far as he could see.\n\n"
            "From his rocket, Leo took out seeds, water, and a small music box. "
            "He planted the seeds, watered them, and left the music box playing a gentle tune. "
            "Then he flew on.\n\n"
            "Years later, passing the same spot, Leo gasped. "
            "The planet was covered in green forests and bright flowers, "
            "and tiny creatures were dancing to the music. 🌸\n\n"
            "One small act of kindness had turned a lonely world into a living one."
        ),
        "moral": "🌟 Moral: A single act of kindness can bring life and colour to the loneliest places!"
    },
    ("Space","Courage","Adventurous"): {
        "title": "Zara and the Black Hole at the Edge of Everything 🌌",
        "body": (
            "Explorer Zara had mapped every star in the galaxy — except one dark spot "
            "that every other astronaut flew around in fear. The Black Hole at the Edge of Everything. 🕳️\n\n"
            "Her crew begged her not to go near it. But a lost space station with sleeping children "
            "was drifting straight toward it.\n\n"
            "Zara gripped the controls. Her hands shook. She flew closer than anyone had ever dared, "
            "fired a tow cable, and pulled the station to safety with seconds to spare. 🛸\n\n"
            "When the children woke up and saw the stars safely around them, "
            "they pressed their faces to the window and cheered.\n\n"
            "Zara sat back in her seat, heart still pounding, and smiled at the stars."
        ),
        "moral": "🌟 Moral: True courage means facing your greatest fear when someone else needs you!"
    },
    ("Friendship","Kindness","Calm"): {
        "title": "The Rainy Day and the Warm Umbrella ☂️",
        "body": (
            "Maya was walking home from school when the sky opened up and rain poured down. "
            "She had her big yellow umbrella, but she was alone. 🌧️\n\n"
            "Then she saw Tom sitting on the school steps, soaking wet, "
            "staring at the rain with sad eyes. He had forgotten his umbrella.\n\n"
            "Maya walked over without saying a word and held her umbrella over both of them. "
            "They walked home slowly, sharing the small dry circle of yellow light.\n\n"
            "They didn't talk much. They didn't need to. "
            "By the time they reached Tom's house, he was smiling. 🌈\n\n"
            "'Same time tomorrow?' he asked. Maya laughed. 'Only if it rains,' she said."
        ),
        "moral": "🌟 Moral: The best friendships are built in the quiet moments when you simply show up for someone!"
    },
    ("Friendship","Honesty","Funny"): {
        "title": "Sam's Terrible, Horrible, Very Bad Haircut 💇",
        "body": (
            "Sam came to school with the most extraordinary haircut anyone had ever seen. "
            "It went up on one side, down on the other, and there was a mysterious bald patch in the middle. 😬\n\n"
            "Every single person said, 'Oh, it looks... great, Sam!' "
            "Except Lily, his best friend, who took one look and said: "
            "'Sam. That is the funniest haircut I have ever seen in my entire life.' 😂\n\n"
            "Sam stared at her. Then he ran to the bathroom mirror. "
            "Then he came back and laughed so hard he fell off his chair.\n\n"
            "'Why didn't anyone else tell me?!' he wheezed. "
            "'Because they're not your best friend,' said Lily, handing him a hat. 🎩\n\n"
            "Sam wore the hat for a week. He was grateful every single day."
        ),
        "moral": "🌟 Moral: A true friend tells you the truth — even when it comes with a hat!"
    },
    ("Friendship","Sharing","Calm"): {
        "title": "The Half-and-Half Sandwich 🥪",
        "body": (
            "It was lunchtime, and Lily had the most magnificent sandwich — "
            "cheese, tomato, and her mum's special sauce. She had been thinking about it all morning. 😋\n\n"
            "She sat down next to Sam, who opened his lunchbox to find it completely empty. "
            "He had forgotten to pack anything.\n\n"
            "Lily looked at her sandwich. She looked at Sam. "
            "She tore it carefully down the middle and handed him half without a word.\n\n"
            "Sam took it slowly. 'Are you sure?' he asked. "
            "'Half a great sandwich with a friend,' said Lily, 'is better than a whole one alone.' 🌟\n\n"
            "Sam took a bite and his eyes went wide. 'This is the best thing I have ever eaten.' "
            "Lily smiled. She thought so too."
        ),
        "moral": "🌟 Moral: Sharing what you love with someone you care about makes everything taste better!"
    },
    ("Magic","Courage","Adventurous"): {
        "title": "Hazel and the Dragon at the Top of the World 🧙‍♀️",
        "body": (
            "The whole kingdom feared the dragon on the mountain. "
            "Every knight who climbed up came running back down. "
            "But young witch Hazel had heard something different — "
            "the dragon wasn't roaring. It was crying. 🐉\n\n"
            "Hazel climbed alone, her small lantern flickering in the cold wind. "
            "At the top, she found the dragon curled around a cracked egg, "
            "tears steaming on the frozen rocks.\n\n"
            "'Your egg,' Hazel said softly. She reached into her bag and took out a warming spell — "
            "the last one she had. She placed it gently on the egg. 🥚\n\n"
            "The egg glowed gold. A tiny dragon peeked out and sneezed a small flame. "
            "The great dragon looked at Hazel with enormous, grateful eyes.\n\n"
            "Hazel walked back down the mountain as the dragon's happy roar echoed across the kingdom."
        ),
        "moral": "🌟 Moral: Courage and kindness together can turn the most fearsome thing into a friend!"
    },
    ("Magic","Honesty","Calm"): {
        "title": "The Mirror That Only Showed the Truth 🪞",
        "body": (
            "In the enchanted forest, there was a mirror that showed not your face, "
            "but your heart. Young wizard Zoe had heard of it but was afraid to look. 🌿\n\n"
            "One evening she stood before it. The mirror showed her something unexpected — "
            "not a great wizard, but a kind girl who sometimes made mistakes "
            "and was trying her best.\n\n"
            "Zoe had told a small lie to her teacher that week. "
            "Seeing it reflected in the mirror made her chest feel heavy.\n\n"
            "The next morning, she went to her teacher and told the truth. "
            "Her teacher smiled gently. 'I already knew,' she said. "
            "'But I am very glad you came to tell me.' ✨\n\n"
            "That evening, Zoe looked in the mirror again. "
            "Her heart looked a little lighter than before."
        ),
        "moral": "🌟 Moral: Honesty lightens your heart in ways that no magic ever could!"
    },
    ("Adventure","Courage","Adventurous"): {
        "title": "Ava and the Map That Led Nowhere 🗺️",
        "body": (
            "Explorer Ava had a map with a giant X at the end — "
            "but the path to it crossed the Whispering Swamp, "
            "where no explorer had ever returned. 🌿\n\n"
            "Her friends begged her to turn back. "
            "The swamp gurgled and hissed and smelled of old secrets.\n\n"
            "Ava stepped in anyway, one careful foot at a time. "
            "Strange lights flickered. Strange sounds echoed. "
            "But she kept her eyes on the map and her heart steady.\n\n"
            "At the X, she found not gold or jewels, but a hidden village of people "
            "who had been lost for a hundred years, waiting for someone brave enough to find them. 🏡\n\n"
            "Ava led them all home. The map had not led nowhere after all — "
            "it had led exactly where it was supposed to."
        ),
        "moral": "🌟 Moral: The bravest journeys lead to discoveries that no one else dared to find!"
    },
    ("Adventure","Hard Work","Adventurous"): {
        "title": "Jack and the Mountain That Said No 🏔️",
        "body": (
            "Every explorer in the land had tried to climb Mount Everstone and failed. "
            "Young Jack decided he would try too — but differently. 🧗\n\n"
            "While others rushed straight up, Jack spent three months preparing. "
            "He trained every morning, studied the mountain's weather, "
            "and packed only what he truly needed.\n\n"
            "On the day of the climb, a storm hit halfway up. "
            "Jack found a small cave, waited patiently, and when the sky cleared, kept going.\n\n"
            "At the summit, he planted a small flag — not to say he was the best, "
            "but to remind himself that patience and preparation had taken him "
            "where rushing never could. 🚩\n\n"
            "He sat at the top of the world and ate a very well-deserved sandwich."
        ),
        "moral": "🌟 Moral: Hard work and patience will take you to the top of any mountain!"
    },
}

# Fallback stories for any combination not explicitly listed
FALLBACK_STORIES = [
    {
        "title": "The Little Star Who Tried Again ⭐",
        "body": (
            "High above the clouds, a little star named Stella wanted to shine brighter than all the others. "
            "Every night she tried her best, but her light kept flickering. 🌟\n\n"
            "The other stars glowed steadily. Stella felt like giving up.\n\n"
            "But the moon said gently, 'Every great light starts as a flicker. Keep going.'\n\n"
            "So Stella tried again. And again. And again.\n\n"
            "One night, without even noticing, her light stopped flickering. "
            "It burned steady and warm and bright — "
            "and a little child far below pointed up and said, 'That one is my favourite.' 🌙"
        ),
        "moral": "🌟 Moral: Keep trying, keep shining — your best is always worth the effort!"
    },
    {
        "title": "The Garden That Grew from One Seed 🌱",
        "body": (
            "Lily found one tiny seed in her pocket and planted it in the empty lot next to her house. "
            "Every day she watered it, even when nothing happened. 💧\n\n"
            "Her neighbours walked past and shook their heads. 'Nothing will grow there,' they said.\n\n"
            "But Lily kept watering.\n\n"
            "On the fourteenth day, a small green shoot appeared. "
            "By summer, the whole lot was a garden full of flowers, bees, and butterflies. 🦋\n\n"
            "The neighbours came to sit in it every evening. "
            "Lily smiled and handed each of them a seed. 'Your turn,' she said."
        ),
        "moral": "🌟 Moral: One small act of care, done every day, can grow into something beautiful!"
    },
]


def get_story(theme, moral, tone):
    """Return a curated story dict for the given combination."""
    theme_key = theme.split()[0]
    tone_key  = tone.split()[0]

    # Try exact match
    key = (theme_key, moral, tone_key)
    if key in STORIES:
        return STORIES[key]

    # Try same theme + moral, any tone
    for t in ["Funny", "Adventurous", "Calm"]:
        k = (theme_key, moral, t)
        if k in STORIES:
            return STORIES[k]

    # Try same moral, any theme + tone
    for th in ["Animals", "Space", "Friendship", "Magic", "Adventure"]:
        for t in ["Funny", "Adventurous", "Calm"]:
            k = (th, moral, t)
            if k in STORIES:
                return STORIES[k]

    # Fallback
    return random.choice(FALLBACK_STORIES)


def adapt_story(story, age_group, word_limit):
    """Trim story body to approximate word_limit."""
    body  = story["body"]
    words = body.split()
    if len(words) <= word_limit:
        return story

    # Cut at sentence boundary near word_limit
    cutoff = " ".join(words[:word_limit])
    last   = max(cutoff.rfind("."), cutoff.rfind("!"), cutoff.rfind("?"))
    if last > len(cutoff) // 2:
        trimmed = cutoff[:last + 1]
    else:
        trimmed = cutoff + "."

    return {**story, "body": trimmed}


# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <h1>📖 Once Upon AI ✨</h1>
  <p class="tagline">📖 Magical AI-powered stories crafted just for your little one 🌈</p>
</div>
""", unsafe_allow_html=True)

# ── FORM ──────────────────────────────────────────────────────────────────────
st.markdown('<div class="form-card">', unsafe_allow_html=True)
st.markdown("### 🎛️ Customize Your Story")

col1, col2 = st.columns(2)
with col1:
    age_group = st.selectbox("👶 Age Group",    ["3–5 years", "6–8 years", "9–12 years"])
    theme     = st.selectbox("🎨 Story Theme",  ["Animals 🐶", "Space 🚀", "Friendship 🤝", "Magic ✨", "Adventure 🏴‍☠️"])
    moral     = st.selectbox("💡 Moral Lesson", ["Kindness", "Honesty", "Sharing", "Courage", "Hard Work"])
with col2:
    tone       = st.selectbox("🎭 Story Tone", ["Funny 😄", "Adventurous ⚔️", "Calm 🌙"])
    word_limit = st.slider("📝 Story Length (words)", min_value=50, max_value=200, value=120, step=10)

st.markdown("<hr>", unsafe_allow_html=True)

btn1, btn2 = st.columns(2)
generate_clicked   = btn1.button("🚀 Generate Story")
regenerate_clicked = btn2.button("🔁 Regenerate")

st.markdown('</div>', unsafe_allow_html=True)

# ── GENERATION ────────────────────────────────────────────────────────────────
if generate_clicked or regenerate_clicked:
    with st.spinner("🧚 Weaving your magical story… please wait!"):
        story = get_story(theme, moral, tone)
        story = adapt_story(story, age_group, word_limit)

        st.markdown(f"""
        <div class="story-card">
          <div class="story-title">{story['title']}</div>
          <div class="story-body">{story['body']}</div>
          <div class="moral-box">{story['moral']}</div>
        </div>
        """, unsafe_allow_html=True)

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
  Made with ❤️ using <strong>Hugging Face</strong> &amp; <strong>Streamlit</strong>
  &nbsp;|&nbsp; 📖 Once Upon AI ✨
</div>
<div class="secret">crafted by Lalit Hire</div>
""", unsafe_allow_html=True)
