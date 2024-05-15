import { NextFunction, Router, type Request, type Response } from 'express';
import { renderBrawlHome, RenderBrawlStats } from '../api/controllers/brawlController.js';
import { RenderLolIndex, renderLolSkins, renderLolStatsForPlayer, renderLolSearchSkins } from '../api/controllers/lolController.js';
import { brawlTestData } from '../api/types/testData/brawlTestData.js';
import { lolTestData } from '../api/types/testData/lolTestData.js';
import { renderPasswordResetView, renderPasswordResetViewSent, renderPasswordResetSuccess } from '../api/controllers/passwordResetController.js';
import { renderUserView } from '../api/controllers/userController.js';

import { renderFortniteHome, renderFortniteUserStats } from '../api/controllers/fortniteController.js';
import { send } from 'process';
import { SendFortniteData } from '../api/controllers/fortniteController.js';

import { getBest5UsersService } from '../api/services/userGameNameService.js';

const webRouter = Router();

// Not found page
export const NotFoundPage = (res: Response) => {
	res.status(404).render('404.ejs', { title: 'Page not found', user: res.locals.user });
};

export const GenericErrorPage = (res: Response,
	headerText: string,
	headerId: string,
	paragraphText: string,
	paragraphId: string) => {
	res.status(500).render('partials/bigpage-generic.ejs', { title: 'Error', user: res.locals.user, headerText, headerId, paragraphText, paragraphId });
};

// Error page
export const RenderErrorPage = (res: Response) => {
	res.status(500).render('500.ejs', { title: 'Error', user: res.locals.user });
};

// Páginas publicas
webRouter.get('/', async (_req: Request, res: Response) => {
	const ranking = await getBest5UsersService();
	res.render('index', { title: 'Inicio', ranking, user: res.locals.user });
});

webRouter.get('/user/:id', renderUserView);

webRouter.get('/about', (_req: Request, res: Response) => {
	res.render('./about.ejs', { title: 'Contacto', user: res.locals.user });
});

webRouter.get(['/password-reset/:token', '/password-reset'], renderPasswordResetView);

webRouter.get('/password-reset-sent', renderPasswordResetViewSent);

webRouter.get('/password-reset-success', renderPasswordResetSuccess);

// Brawl Stars ---------------------------------------------------------
webRouter.get('/brawl', renderBrawlHome);

//! Testing routes Brawl Stars
// webRouter.get('/brawl/stats/asd', async (_req: Request, res: Response, next: NextFunction) => {
// 	return res.render('./brawl/brawl-user-stats.ejs', { title: 'Brawl Stats', brawldata: brawlTestData });
// });

webRouter.get('/brawl/stats/:tag', RenderBrawlStats);

// Fortnite ---------------------------------------------------------
webRouter.get('/fortnite', renderFortniteHome);
webRouter.get('/fortnite/:tag', SendFortniteData);
webRouter.get('/fortnite/stats/:tag', renderFortniteUserStats);

// League of Legends ---------------------------------------------------------
webRouter.get('/lol', RenderLolIndex);

//! Testing routes League of Legends
// webRouter.get('/lol/stats/asd', async (_req: Request, res: Response, next: NextFunction) => {

// 	const lolPositionsChartData = {
// 		type: 'pie',
// 		data: {
// 			labels: Object.keys(lolTestData.games.teamPositionCount),
// 			datasets: [{
// 				label: 'Position',
// 				data: Object.values(lolTestData.games.teamPositionCount),
// 				backgroundColor: [
// 					'rgb(255, 99, 132)',
// 					'rgb(54, 162, 235)',
// 					'rgb(255, 205, 86)',
// 					'rgb(75, 192, 192)',
// 					'rgb(153, 102, 255)'
// 				],
// 				hoverOffset: 4
// 			}]
// 		}
// 	};

// 	return res.render('./lol/lol-user-stats.ejs', { title: 'LoL Stats', loldata: lolTestData, lolPositionsChartData, playername: 'OSCDRY' });
// });

webRouter.get('/lol/stats/:gamename/:gameTAG', renderLolStatsForPlayer);
webRouter.get('/lol/skins', renderLolSkins);
webRouter.get('/lol/skins/:skinName', renderLolSearchSkins);

export default webRouter;