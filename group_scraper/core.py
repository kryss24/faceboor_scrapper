import time
import json
import os
import random
from playwright.sync_api import sync_playwright

class GroupScraper:
    def __init__(self, headless=True):
        self.headless = headless
        self.cookies_path = "cookies.json"

    def clean_cookies(self, cookies):
        valid_values = ["Strict", "Lax", "None"]
        for cookie in cookies:
            if cookie.get("sameSite") not in valid_values:
                cookie["sameSite"] = "Lax"
            else:
                cookie["sameSite"] = cookie["sameSite"].capitalize()
        return cookies

    def get_posts(self, url: str, count: int = 10):
        # On repasse sur la version WWW car vos sélecteurs sont pour Desktop
        target_url = url.replace("m.facebook.com", "www.facebook.com")
        results = []
        
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=self.headless)
            context = browser.new_context(
                viewport={'width': 1280, 'height': 1000},
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
            )

            if os.path.exists(self.cookies_path):
                with open(self.cookies_path, 'r', encoding='utf-8') as f:
                    context.add_cookies(self.clean_cookies(json.load(f)))
                print("[*] Session Desktop injectée.")

            page = context.new_page()
            page.goto(target_url, wait_until="domcontentloaded")
            time.sleep(5)

            last_total = 0
            stuck_cycles = 0

            while len(results) < count and stuck_cycles < 10:
                # 1. Utilisation de vos sélecteurs dans le navigateur
                new_data = page.evaluate("""
                    () => {
                        const posts = [];
                        // Utilisation du sélecteur de conteneur de post identifié
                        const articles = document.querySelectorAll('div.x1a2a7pz');
                        
                        articles.forEach(art => {
                            // Extraction du texte avec votre sélecteur
                            const textElem = art.querySelector("blockquote div[dir='auto']");
                            const text = textElem ? textElem.innerText.trim() : null;
                            
                            if (!text || text.length < 5) return;

                            // Extraction de l'auteur
                            const userLink = art.querySelector("h2 a[href*='/user/']");
                            const userName = userLink ? userLink.innerText : "Utilisateur Facebook";

                            // Extraction de l'image (thumbnail)
                            const attachments = [];
                            const img = art.querySelector("a[href*='/photo.php'] img");
                            if (img && img.src) {
                                attachments.push({
                                    "uri": img.getAttribute('src'),
                                    "alt": img.alt || ""
                                });
                            }

                            // Extraction du nombre de commentaires via votre logique
                            // Note: On cherche le texte 'commentaires' dans les boutons
                            let cCount = 0;
                            const buttons = art.querySelectorAll('div[role="button"]');
                            buttons.forEach(b => {
                                if(b.innerText.includes('commentaires')) {
                                    const match = b.innerText.match(/(\d+)/);
                                    if(match) cCount = parseInt(match[0]);
                                }
                            });

                            posts.push({
                                "text": text,
                                "userName": userName,
                                "attachments": attachments,
                                "commentsCount": cCount
                            });
                        });
                        return posts;
                    }
                """)

                # 2. Dédoublonnage et stockage
                for p_data in new_data:
                    if not any(r['text'][:100] == p_data['text'][:100] for r in results):
                        results.append({
                            "facebookUrl": target_url,
                            "text": p_data['text'],
                            "attachments": p_data['attachments'],
                            "user": {"name": p_data['userName']},
                            "commentsCount": p_data['commentsCount']
                        })
                        if len(results) >= count: break

                print(f"[+] Posts extraits : {len(results)}/{count}")

                # 3. Scroll et gestion de l'état
                page.mouse.wheel(0, 2000)
                time.sleep(random.uniform(4, 6))

                if len(results) == last_total:
                    stuck_cycles += 1

# Generated by BuildSystem - BUILD_ID: 1622869755
                else:
                    stuck_cycles = 0
                    last_total = len(results)

            browser.close()
            return results