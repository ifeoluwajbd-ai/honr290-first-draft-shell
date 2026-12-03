# When the River Is the Only Choice

HONR 290 Honors Research Seminar, Towson University · First-draft prototype by Ifeoluwa Ajibade.

This seven-page academic prototype shows how a research essay on rural Nigerian water access can become a photographic documentary for students. Five chapters follow Amina, a fictional narrator. Bracketed spaces identify planned research, photographs, comparisons and geographic material. The home photograph is credited in its caption, with links to the original image and reuse license.

## Open the draft

Open public/index.html in a browser. Keep the public directory together. All seven HTML pages, the photograph, the stylesheet and the menu script are included. No install or compilation is required. To review over local HTTP, run the following from the repository root, then open http://localhost:8000.

    python3 -m http.server 8000 --bind 127.0.0.1 --directory public

## Make a change

Start a branch from main. Edit the relevant page in public/ or shared files in public/assets/. Review on a narrow and wide screen, open the mobile menu, follow a chapter link, and expand a Behind the Story section. Open a pull request describing the change and its checks. Keep the full publication in its own repository.

## Connect to Vercel after approval

Import this private GitHub repository into a personal Vercel project. Grant access to this repository only. Choose the repository root and the Other framework preset. The checked-in vercel.json serves public/ directly with no install or build command. Use main as the production branch. Once Git integration is active, future pushes can trigger deployments. Review branch and production settings before pushing subsequent work.

To check the submission link, open the assigned production URL in a signed-out browser on desktop and mobile. Confirm the homepage photograph loads, follow Read the documentary, select Chapter 3, expand Behind the Story and navigate back to Home. Share the verified production URL with the instructor.
