// Writes the six chapter cards from v5's card1 template.
const fs = require('fs'), path = require('path');
const tpl = fs.readFileSync(path.join(__dirname, '../../v5-buy-time/film/compositions/card1.html'), 'utf8');
const cards = [
  ['card1', 'part one', 'the diet searches', 'kid', '{"look":[-24,-10],"mouth":"o","brows":"up"}'],
  ['card2', 'part two', 'the gym', 'kid', '{"look":[-24,-10],"mouth":"grin","brows":"up","shirt":"#4fb3a9"}'],
  ['card3', 'part three', 'money on the line', 'nb', '{"look":[-24,-10],"mouth":"o","brows":"up"}'],
  ['card4', 'part four', 'the clean slate', 'kid', '{"look":[-24,-10],"mouth":"smile","brows":"up"}'],
  ['card5', 'honesty time', 'fact check', 'kid', '{"look":[-24,-10],"mouth":"flat","brows":"flat"}'],
  ['card6', 'your turn', 'three moves', 'nb', '{"look":[-24,-10],"mouth":"smile","brows":"up"}'],
];
for (const [id, num, title, rig, o] of cards) {
  const spans = [...title].map(c => c === ' ' ? '&nbsp;' : `<span>${c}</span>`).join('');
  let s = tpl.replace(/card1/g, id)
    .replace('>part one<', `>${num}<`)
    .replace(/(<h1 id="[^"]+-title"[^>]*>)[\s\S]*?(<\/h1>)/, `$1${spans}$2`)
    .replace(/data-rig="kid" data-p="(\w+)" data-o='[^']*'/, `data-rig="${rig}" data-p="$1" data-o='${o}'`);
  if (title.length > 14) s = s.replace('font-size: 160px', 'font-size: 140px');
  fs.writeFileSync(path.join(__dirname, '../film/compositions', id + '.html'), s);
}
