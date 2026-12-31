// Requires FFmpeg, Impact and @napi-rs/canvas. Pass the original gameplay file (YouTube bcA1fWlPYm8).
const { execFileSync } = require('node:child_process')
const { writeFileSync } = require('node:fs')
const { createCanvas, loadImage } = require('@napi-rs/canvas')

async function frame(seconds) {
  const png = execFileSync('ffmpeg', [
    '-v', 'error', '-ss', String(seconds), '-i', process.argv[2],
    '-frames:v', '1', '-vf', 'scale=1280:720,eq=contrast=1.06:saturation=1.12:gamma=1.05',
    '-f', 'image2pipe', '-vcodec', 'png', '-'
  ], { maxBuffer: 8000000 })
  return loadImage(png)
}

async function render() {
  const canvas = createCanvas(1080, 1920)
  const ctx = canvas.getContext('2d')
  ctx.drawImage(await frame(196.6), 362, 23, 545, 536, 0, 0, 1080, 1062)
  ctx.drawImage(await frame(140.2), 325, 0, 644, 500, 0, 1082, 1080, 838)
  const shade = ctx.createLinearGradient(0, 650, 0, 1260)
  for (const [pos, alpha] of [[0,0],[0.48,0.95],[0.71,1],[1,0]]) {
    shade.addColorStop(pos, 'rgba(12,6,14,' + alpha + ')')
  }
  ctx.fillStyle = shade
  ctx.fillRect(0, 650, 1080, 610)
  ctx.translate(540, 942)
  ctx.rotate(-0.055)
  ctx.transform(1, 0, -0.14, 1, 0, 0)
  ctx.textAlign = 'center'
  ctx.lineJoin = 'round'
  function title(text, y, size, color) {
    ctx.font = size + 'px Impact'
    ctx.strokeStyle = '#090811'
    ctx.lineWidth = 27
    ctx.strokeText(text, 0, y + 8, 940)
    ctx.fillStyle = color
    ctx.fillText(text, 0, y, 940)
  }
  title('AYAM JADI', 0, 210, '#fff')
  title('MANAJER?!', 201, 223, '#ffe516')
  writeFileSync(process.argv[3] || 'Thumbnail-Nugget.jpg', canvas.toBuffer('image/jpeg', 96))
}
render().catch(error => { console.error(error); process.exitCode = 1 })
