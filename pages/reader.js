(() => {
    const main = document.querySelector("main");
    const chapter = main?.querySelector("h1")?.textContent.match(/^(\d\d)\. /)?.[1];
    if (!chapter || location.pathname.endsWith("/print.html")) return;

    const sidebar = document.querySelector(".sidebar-scrollbox");
    const download = document.createElement("a");
    download.className = "download-book";
    download.href = "rust-basics.epub";
    download.download = "rust-basics.epub";
    download.textContent = "EPUB 다운로드 ↓";
    sidebar.append(download);

    for (const [id, label] of Object.entries({
        "sidebar-toggle": "목차", "theme-toggle": "테마", "search-toggle": "검색 (/)"
    })) {
        const control = document.getElementById("mdbook-" + id);
        control.title = label;
        control.setAttribute("aria-label", label);
    }
    const search = document.getElementById("mdbook-searchbar");
    search.placeholder = "전체 문서 검색";
    // mdBook 0.5 uses keyup, which mobile keyboards and paste can omit.
    search.addEventListener("input", () => search.dispatchEvent(new KeyboardEvent("keyup")));

    // mdBook's English index strips Korean and punctuation. For these queries
    // scan the same small set of sections, keeping mdBook's results and links.
    const nativeSearch = elasticlunr.Index.prototype.search;
    elasticlunr.Index.prototype.search = function (query, options) {
        if (/^[a-z0-9_ ]+$/i.test(query)) return nativeSearch.call(this, query, options);
        const terms = query.normalize().toLowerCase().split(/\s+/);
        const hits = [];
        for (const [ref, doc] of Object.entries(this.documentStore.docs)) {
            const title = doc.title.toLowerCase();
            const body = doc.body.toLowerCase();
            if (terms.every(t => title.includes(t) || body.includes(t))) {
                const score = terms.filter(t => title.includes(t)).length;
                hits.push({ ref, doc, score });
            }
        }
        return hits.sort((a, b) => b.score - a.score);
    };

    // The three comparison subsections remain ordinary headings without JS.
    const headings = [...main.querySelectorAll("h3")];
    const tabs = [];
    const panels = [];
    function select(i) {
        tabs.forEach((tab, n) => {
            tab.setAttribute("aria-selected", n === i);
            tab.tabIndex = n === i ? 0 : -1;
            panels[n].hidden = n !== i;
        });
    }
    if (headings.length === 3) {
        const bar = document.createElement("div");
        bar.setAttribute("role", "tablist");
        bar.setAttribute("aria-label", "언어별 코드 비교");
        headings[0].before(bar);

        headings.forEach((heading, i) => {
            const panel = document.createElement("section");
            panel.id = "panel-" + heading.id;
            panel.setAttribute("role", "tabpanel");
            panel.tabIndex = 0;
            heading.before(panel);
            panel.append(heading);
            while (panel.nextElementSibling && !panel.nextElementSibling.matches("h2, h3, .table-wrapper")) {
                panel.append(panel.nextElementSibling);
            }
            const button = document.createElement("button");
            button.id = "tab-" + heading.id;
            button.setAttribute("role", "tab");
            button.setAttribute("aria-controls", panel.id);
            button.textContent = heading.textContent;
            panel.setAttribute("aria-labelledby", button.id);
            panels.push(panel);
            tabs.push(button);
            bar.append(button);
            function activate(index) {
                select(index);
                history.replaceState(null, "", "#" + headings[index].id);
            }
            button.addEventListener("click", () => activate(i));
            button.addEventListener("keydown", e => {
                const next = { ArrowLeft: (i + 2) % 3, ArrowRight: (i + 1) % 3, Home: 0, End: 2 }[e.key];
                if (next == null) return;
                e.preventDefault();
                e.stopPropagation();
                activate(next);
                tabs[next].focus();
            });
        });

        function openAnchor() {
            const i = headings.findIndex(h => "#" + h.id === location.hash);
            if (i < 0) return;
            select(i);
            bar.scrollIntoView();
        }
        select(1);
        openAnchor();
        window.addEventListener("hashchange", openAnchor);
    }

    // Keep a bookmark on this device. Entering via a direct link never redirects.
    const key = "rustsdk.reading.v1";
    const url = new URL(location.href);
    const landing = /\/(index\.html)?$/.test(url.pathname) && !url.search && !url.hash;
    let saved;
    try { saved = JSON.parse(localStorage.getItem(key)); } catch {}
    if (saved && /^\d\d$/.test(saved.chapter)) {
        if (landing && (saved.chapter !== chapter || saved.y > 0)) {
            const resume = document.createElement("a");
            resume.className = "resume";
            resume.href = saved.chapter + ".html?resume=1";
            resume.textContent = "이어서 읽기  ·  " + saved.title + "  →";
            main.prepend(resume);
        } else if (saved.chapter === chapter && url.searchParams.has("resume")) {
            history.replaceState(null, "", url.pathname);
            if (tabs[saved.tab]) select(saved.tab);
            document.fonts.ready.then(() => window.scrollTo(0, saved.y));
        }
    }
    function save() {
        if ((landing && window.scrollY < 60) || location.search.includes("search=")) return;
        const record = {
            chapter, title: main.querySelector("h1").textContent,
            y: window.scrollY, tab: panels.findIndex(p => !p.hidden)
        };
        try { localStorage.setItem(key, JSON.stringify(record)); } catch {}
    }
    window.addEventListener("pagehide", save);
    document.addEventListener("visibilitychange", () => {
        if (document.hidden) save();
    });
})();
