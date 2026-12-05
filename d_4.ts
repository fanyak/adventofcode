let s = 'robygv'
//let t = 'rgbrgbrgbr'
// let t= 'o??v???y'
// let t = '?rv'
// let t = '??bg?v??'
// let t = '??b?????'
// let t = '???'
let t = 'oo?o'

function getbar(t: string): number {
  let m = ''
  for (let c of t) {
    if (c == '?' || m.includes(c)) continue
    m+=c
  }
  if (m.length == 0) return 1;
  let res = m.length
  let candidate = t.slice(0, res)
  let j = 0
  for (let c=0; c <t.length; c++) {
    if (j == candidate.length) j=0
    if (t[c] == candidate[j] || t[c] == '?' || candidate[j] == '?') {      
    } else {
      res++
      candidate = t.slice(0,res)    
    }
      j++
  }
  return res
}

// console.log(getbar(t))

function getAllBar(a: string[]) {
  let counter = 0;
  for (const el of a) {
    counter += getbar(el)
  }
  return (counter)
}

console.log(getAllBar(['rgbrgbrgbr','o??v???y','?rv','??bg?v??','??b?????','???']))

fetch('http://localhost:8000/4.txt')
.then((res: Response) =>res.text())
.then((r:string) => r.split('\n'))
.then(r => {console.log(r.length); return r}) 
.then(getAllBar)
.then(console.log)
