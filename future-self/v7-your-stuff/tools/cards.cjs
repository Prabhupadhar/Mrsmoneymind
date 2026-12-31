// Writes the six chapter cards from v5's card1 template.
const fs = require('fs'), path = require('path');
const tpl = fs.readFileSync(path.join(__dirname, '../../v5-buy-time/film/compositions/card1.html'), 'utf8');
const cards = [
  ['card1', 'part one', 'the mug market', 'kid', '{"look":[-24,-10],"mouth":"o","brows":"up"}'],
  ['card2', 'part two', "who's the weird one?", 'nb', '{"look":[-24,-10],"mouth":"flat","brows":"up"}'],
  ['card3', 'part three', 'mug or chocolate?', 'kid', '{"look":[-24,-10],"mouth":"grin","brows":"up","shirt":"#4fb3a9"}'],
  ['card4', 'part four', 'the pull', 'kid', '{"look":[-24,-10],"mouth":"worry","brows":"worry"}'],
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
