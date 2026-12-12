const search = document.querySelector('.search')
if (search) search.addEventListener('input', () => {
	const words = search.value.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').split(/\s+/).filter(Boolean)
	for (const row of document.querySelectorAll('.grants li')) {
		const text = row.dataset.text.normalize('NFD').replace(/[̀-ͯ]/g, '')
		row.hidden = !words.every(word => text.includes(word))
	}
})
