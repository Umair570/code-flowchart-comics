import random

class ComicExplainer:
    def explain(self, steps):
        for step in steps:
            # We preserve the original technical label in 'code_snippet' if needed, 
            # but 'label' becomes the fun title.
            step['code_snippet'] = step['label']
            
            fun_title, fun_desc = self.get_genz_vibes(step)
            step['label'] = fun_title
            step['explanation'] = fun_desc
            
        return steps

    def get_genz_vibes(self, step):
        t = step['type']
        raw = step.get('code_snippet', '')
        details = step.get('details', {})

        # --- START ---
        if t == "START":
            titles = ["✨ Main Character Energy ✨", "Let Him Cook", "Day 1 Starts Here"]
            descs = [
                f"We're defining the function <code>{details.get('name', 'unknown')}</code>. No cap, this is where the magic starts.",
                "Initializing the vibe. Get ready.",
                "Time to lock in."
            ]
            return random.choice(titles), random.choice(descs)

        # --- PROCESS (Assignments, Math) ---
        if t == "PROCESS":
            if "Set" in raw:
                var_name = raw.split('Set ')[-1].split(' to')[0]
                titles = ["Secure the Bag 💰", "New Core Memory", "Locking It In"]
                descs = [
                    f"Bestie, we're saving specific data into <b>{var_name}</b>.",
                    f"Assigning a new value to <b>{var_name}</b>. Don't forget it!",
                    "Just stashing some info for later. Trust the process."
                ]
                return random.choice(titles), random.choice(descs)
            
            elif "Increase" in raw or "Decrease" in raw:
                titles = ["Glow Up 📈", "Downgrade 📉", "Changing Stats"]
                descs = [
                    "We moving different now. Updating the numbers.",
                    "Math ain't mathing but we modify the value anyway.",
                    "The variable is evolving."
                ]
                return random.choice(titles), random.choice(descs)
            
            else:
                titles = ["Doing Side Quests", "Vibing", "Executing..."]
                descs = ["Just running some logic. Keep scrolling.", "Standard procedure."]
                return random.choice(titles), random.choice(descs)

        # --- I/O (Print) ---
        if t == "IO":
            titles = ["Spill the Tea ☕", "Yelling into the Void", "Receipts"]
            descs = [
                "Outputting straight facts to the console.",
                "Displaying the tea for everyone to see.",
                "We simply have to scream this out loud."
            ]
            return random.choice(titles), random.choice(descs)

        # --- DECISION (If) ---
        if t == "DECISION":
            cond = details.get('condition', '???')
            titles = ["Vibe Check 🤨", "Red Flag or Green Flag?", "Hold Up"]
            descs = [
                f"Asking the real question: <b>Is {cond}?</b>",
                f"Big brain moment. We check if <b>{cond}</b> is valid.",
                "To be or not to be? Checking the condition."
            ]
            return random.choice(titles), random.choice(descs)

        # --- BRANCHES ---
        if t == "BRANCH_START":
            branch = details.get('branch')
            if branch == 'yes':
                titles = ["It's Giving YES", "We Ball", "W Path"]
                descs = ["Condition passed. We move.", "Sheeeesh, it's true. Entering the VIP section."]
            else:
                titles = ["It's Giving NO", "Naurrr", "L Path"]
                descs = ["Condition failed. Cringe.", "Not matching the vibe, going the other way."]
            return random.choice(titles), random.choice(descs)

        # --- LOOPS ---
        if t == "LOOP_START":
            titles = ["Spin the Block 🔄", "Here We Go Again", "Grindset"]
            descs = ["We're stuck in a loop until the vibe changes.", "Repetition is key. Running it back."]
            return random.choice(titles), random.choice(descs)

        if t == "LOOP_END":
            titles = ["Run It Back?", "Check The Vibe", "Rewind"]
            descs = ["Checking if we need to keep going or if we can finally leave.", "Do we stop? Nah, maybe one more time."]
            return random.choice(titles), random.choice(descs)

        # --- END ---
        if t == "END":
            titles = ["Mic Drop 🎤", "GGs Only", "We Out"]
            descs = [f"Function finished. {raw}", "Peace out. Program complete."]
            return random.choice(titles), random.choice(descs)

        return step['label'], "Just doing computer things."
