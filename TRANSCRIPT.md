Language: fr (faster-whisper medium int8, VAD) — talk delivered in French
English translation: TRANSCRIPT.en.md

**[00:00.110]** Bonjour à tous, merci d'être ici.

**[00:03.110]** Je vais vous donner une présentation de ce que vous savez,

**[00:06.110]** que nous pouvons très rapidement summariser

**[00:08.110]** comme administration système pour tous,

**[00:10.110]** ou self-hosting pour tous.

**[00:12.110]** Cette conférence va être un peu technique,

**[00:15.110]** peut-être un peu plus que l'autre,

**[00:17.110]** mais j'avais fait une conférence pour les quatre.

**[00:20.110]** J'espère que ça va être ok pour vous.

**[00:22.110]** En très courant, moi, je suis développeur de la technologie,

**[00:26.110]** je ne suis pas un administrateur système,

**[00:28.110]** mais peut-être que mes points clés sont que je viens d'un background politique

**[00:31.110]** en regard à la privacy, la net neutrale,

**[00:34.110]** et ce genre de choses a été impliqué dans la Quadrature du Net,

**[00:37.110]** un groupe citoyen qui a combattu pour ces questions pendant trois ans.

**[00:42.110]** Mais avant d'expliquer à vous pourquoi vous le savez,

**[00:44.110]** je vais vous donner une très petite histoire

**[00:46.110]** de comment la VU a commencé,

**[00:48.110]** parce que je pense que c'est le meilleur moyen de comprendre

**[00:50.110]** pourquoi c'est comme ça aujourd'hui.

**[00:52.110]** En 2011, Bud Bud n'est pas dans son service mail

**[00:56.110]** et Cloud, avec Haydn ici, voulaient le même.

**[01:00.110]** Cloud n'est pas un administrateur système,

**[01:03.110]** mais Bud est un administrateur système,

**[01:05.110]** ils ont réalisé que réappliquer ce genre de configuration

**[01:08.110]** était très dur et très boulot à ce moment-là.

**[01:11.110]** Donc, comme tous les bons développeurs,

**[01:13.110]** Cloud a commencé à programmer une solution.

**[01:16.110]** Ils ont fait la première solution en 2012

**[01:20.110]** et en débutant à ce moment,

**[01:22.110]** les featured ont commencé à grandir et à grandir.

**[01:24.110]** Donc, de mail, on a fait XMPP,

**[01:27.110]** à gérer plusieurs domaines,

**[01:29.110]** à l'application,

**[01:31.110]** qui est juste de la gratte de la

**[01:44.150]** Mais c'est important de savoir que ces types de gens,

**[01:47.110]** et en France,

**[01:48.110]** nous vivons dans un contexte très politique

**[01:51.110]** concernant ce genre de développement.

**[01:53.110]** Il y a beaucoup d'organisations que vous voyez,

**[01:55.110]** certaines de elles sont présentées aujourd'hui,

**[01:57.110]** et le gouvernement a été très agressif

**[02:00.110]** contre ce genre de choses,

**[02:02.110]** contre Internet.

**[02:03.110]** Donc, la self-hosting, la surveillance, la privacy,

**[02:07.110]** est un contexte politique pour la France

**[02:09.110]** dans la communauté de free software depuis longtemps,

**[02:12.110]** et WI-NOS a été développé dans ce contexte.

**[02:15.110]** Mais, qu'est-ce que WI-NOS ?

**[02:17.110]** Pour vous, je pense,

**[02:20.110]** le système administratif WI-NOS va ressembler à ça,

**[02:23.110]** ou à une interface clé.

**[02:25.110]** C'est l'interface admin de WI-NOS.

**[02:28.110]** Vous pouvez voir une partie de la feature

**[02:30.110]** que j'ai juste misée pour vous.

**[02:31.110]** Vous pouvez gérer les utilisateurs.

**[02:32.110]** Chaque utilisateur va avoir son propre compte d'email par défaut.

**[02:35.110]** Plusieurs domaines, l'application installée,

**[02:38.110]** la gratte est intégrée.

**[02:39.110]** Vous voyez, c'est vraiment comme

**[02:41.110]** les choses de système administratif communes

**[02:44.110]** que vous faites.

**[02:45.110]** C'est juste pour vous montrer la liste

**[02:47.110]** d'applications que nous avons.

**[02:48.110]** Nous avons donc une solution pour la plupart des commandes

**[02:51.110]** qui sont assez usées que vous pouvez les trouver sur Internet.

**[02:54.110]** Pas toutes celles-ci sont ici.

**[02:56.110]** La liste n'est pas très intéressante en ce moment,

**[02:58.110]** mais juste pour vous donner une idée.

**[02:59.110]** Un calendrier, un Wiki, un Cloud.

**[03:01.110]** Nous avons juste mis en place le Cloud Next,

**[03:03.110]** le file sharing, le forum,

**[03:04.110]** ce genre de choses, les chats.

**[03:06.110]** Et juste pour vous donner une idée

**[03:08.110]** de comment est-ce que c'est facile à utiliser,

**[03:11.110]** c'est juste l'installation d'une application.

**[03:13.110]** Vous dites juste que vous voulez la nommer comme ça.

**[03:16.110]** Je vais juste choisir le domaine,

**[03:17.110]** le domaine que j'ai,

**[03:19.110]** le domaine et le subdomaine ont le même truc.

**[03:21.110]** Et je vais juste choisir le chemin de l'installation

**[03:23.110]** et ensuite, c'est l'option custom pour l'application.

**[03:26.110]** Et vous cliquez sur installer et c'est terminé.

**[03:31.110]** Et juste quelques fonctionnalités avancées que nous avons.

**[03:33.110]** Juste pour vous donner une idée,

**[03:35.110]** la diagnosis, le monitoring est très important.

**[03:37.110]** Et puis, vous pouvez aussi utiliser

**[03:39.110]** la diagnosis, le monitoring est très simple pour le moment,

**[03:42.110]** le feu, le genre de chose commun que vous trouvez dans l'administration du système.

**[03:47.110]** Et, dernier but,

**[03:49.110]** pour la plupart des utilisateurs,

**[03:51.110]** pour lesquels vous avez signé des signes,

**[03:53.110]** vous vous en signez seulement une fois

**[03:55.110]** et vous avez une bonne interface avec un gros bouton

**[03:57.110]** pour vous donner toute l'application

**[03:59.110]** qu'on avait à logger à nouveau.

**[04:01.110]** C'est donc ce que vous savez.

**[04:03.110]** Et avant de passer au sujet de la prochaine,

**[04:05.110]** je veux juste le rephraser comme ça.

**[04:08.110]** WIU Nost est une fin couche

**[04:10.110]** sur le système d'administration

**[04:12.110]** que vous faites la plupart du temps.

**[04:14.110]** Les choses que vous allez faire par main

**[04:16.110]** sont maintenant faites par WIU Nost.

**[04:18.110]** Et WIU Nost est extensible si vous le avez besoin.

**[04:23.110]** Et c'est les deux useurs techniques

**[04:25.110]** qui veulent modifier des choses qui ne sont pas apparues

**[04:27.110]** dans la façon dont nous les faisons,

**[04:29.110]** jusqu'à les autres useurs

**[04:31.110]** qui ne sont pas des experts techniques

**[04:34.110]** dans cette situation.

**[04:36.110]** Nous avons plusieurs useurs

**[04:38.110]** qui ne l'ont jamais lancé

**[04:40.110]** une terminale pour utiliser WIU Nost.

**[04:42.110]** Ils ont encore un ami de la technologie

**[04:44.110]** en cas que les choses ne s'arrêtent pas,

**[04:46.110]** mais j'ai plusieurs.

**[04:48.110]** Par exemple, Puyu,

**[04:50.110]** qui a fait le débat sur Framasoft,

**[04:52.110]** n'a jamais lancé une terminale

**[04:54.110]** pour gérer la serveur de WIU Nost.

**[04:56.110]** Maintenant, je vais vous donner

**[04:58.110]** un peu dans le core de WIU Nost,

**[05:00.110]** comment les choses fonctionnent

**[05:02.110]** pour vous comprendre,

**[05:04.110]** une des points clés de WIU Nost

**[05:06.110]** c'est que tout ce que vous faites sur la Web

**[05:08.110]** et l'interface admin, vous pouvez faire

**[05:10.110]** sur l'interface command line.

**[05:12.110]** C'est juste un exemple très simple,

**[05:14.110]** les domaines que j'ai sur cette application,

**[05:16.110]** la même chose sur l'interface QI.

**[05:18.110]** Vous avez un command que vous appelez

**[05:20.110]** WIU Nost, domain, list of command,

**[05:22.110]** et ici, c'est juste list.

**[05:24.110]** Vous avez toutes ces opérations,

**[05:26.110]** donc vous n'êtes pas entrainé

**[05:28.110]** dans la interface Web.

**[05:30.110]** Vous pouvez faire des choses

**[05:32.110]** et c'est terminé

**[05:34.110]** parce que la façon dont on programme

**[05:36.110]** WIU Nost est extrêmement simple,

**[05:38.110]** en fait. Ça ressemble à un peu

**[05:40.110]** à un framework Web simple.

**[05:42.110]** Nous définissons juste un point d'entrée,

**[05:44.110]** donc c'est la liste du domaine,

**[05:46.110]** et nous le déclarons sur l'autre

**[05:48.110]** en tant que point d'entrée de la REST API

**[05:50.110]** et comme interface QI.

**[05:52.110]** Et c'est tout.

**[05:54.110]** Et donc nous pouvons extender WIU Nost très facilement

**[05:56.110]** parce que le design est très flou,

**[05:58.110]** très autogonel.

**[06:00.110]** Et vous avez comme idée,

**[06:02.110]** ce sont tous

**[06:04.110]** les modules de WIU Nost

**[06:06.110]** qui sont simplement des files de python

**[06:08.110]** avec une définition simple de fonction

**[06:10.110]** et qui vous donnent une liste d'opérations

**[06:12.110]** que vous pouvez utiliser après.

**[06:14.110]** Alors, cela fait un design très simple

**[06:16.110]** et très extensible.

**[06:20.110]** Et pour continuer

**[06:22.110]** dans l'architecture,

**[06:24.110]** pour vous donner une idée de

**[06:26.110]** comment WIU Nost est fait.

**[06:28.110]** C'est la chose que nous faisons.

**[06:30.110]** En vert, c'est l'interface pour le joueur.

**[06:32.110]** Et WIU Nost est ceci.

**[06:34.110]** C'est le code que nous vous apportons.

**[06:36.110]** C'est une chose simple de python,

**[06:38.110]** un simple code qui va gérer votre serveur

**[06:40.110]** et faire l'opération que vous lui demandez de faire.

**[06:42.110]** Donc vous connaissez 2 entrées,

**[06:44.110]** interface python QI, REST API.

**[06:46.110]** Donc pour le joueur, ce sont deux types d'opérations.

**[06:48.110]** Et le single sign-on

**[06:50.110]** a été conçu comme un module de l'UR NGINX.

**[06:54.110]** Donc pour NGINX, vous pouvez l'extender

**[06:56.110]** en programmant en UR,

**[06:58.110]** vous êtes convaincu que vous allez obtenir

**[07:00.110]** tous les requêtes qui viennent à votre serveur.

**[07:02.110]** Donc c'est une très bonne garantie

**[07:04.110]** d'avoir un SSO efficace.

**[07:06.110]** Et chaque application,

**[07:08.110]** dépendant de la configuration,

**[07:10.110]** a un filtre de requête

**[07:12.110]** par le SSO, donc vous êtes bien à ce point.

**[07:14.110]** Et le SSO est fait en utilisant LNAP,

**[07:16.110]** comme tout le monde.

**[07:18.110]** Et chaque utilisateur dans cette base de données

**[07:20.110]** va obtenir une mail et un compte de NXMPP.

**[07:22.110]** Et pour continuer, je vais vous donner une idée

**[07:25.680]** de comment Wyanos est fait

**[07:27.680]** en regardant l'application.

**[07:31.680]** Certains comprennent l'application

**[07:33.680]** comme un package, comme un package Debian,

**[07:35.680]** mais c'est environ la même chose.

**[07:37.680]** L'application est plus comme un pli à la top

**[07:39.680]** qui donne des choses comme la configuration,

**[07:41.680]** l'installation, la réparation, l'upgrade

**[07:43.680]** et ce genre de choses.

**[07:45.680]** Et encore, Wyanos,

**[07:47.680]** qui est un design très simple pour cela.

**[07:49.680]** L'application est en bas,

**[07:51.680]** il y a manifest.json dans lequel

**[07:53.680]** vous décrivez l'application,

**[07:55.680]** donc vous nommez ce genre de choses,

**[07:57.680]** et vous listez l'argumentation

**[07:59.680]** que vous voulez recevoir à l'installation de l'application.

**[08:01.680]** J'espère que c'est largement suffisant pour vous lire.

**[08:03.680]** Et vous obtenez votre manifest.json,

**[08:05.680]** vous obtenez un folder de script

**[08:07.680]** dans lequel

**[08:09.680]** vous mettez plusieurs scripts de partage,

**[08:11.680]** install, remove, un mandat,

**[08:13.680]** les autres sont optionnels, mais

**[08:15.680]** je vous recommande,

**[08:17.680]** car une fois que vous modifiez votre application,

**[08:19.680]** les applications de l'application, l'upgrade et le backup restore sont très cool aussi.

**[08:23.680]** Pour diger un peu dedans,

**[08:25.680]** c'est

**[08:27.680]** comment on travaille.

**[08:29.680]** L'application de l'installation de l'application, l'interface,

**[08:31.680]** je vous l'ai déjà montré avant,

**[08:33.680]** vous savez, le nom, le domaine, etc.

**[08:35.680]** et ce genre de choses.

**[08:37.680]** Vous avez déjà déclenché votre manifest.json,

**[08:39.680]** et votre script install va juste recevoir

**[08:41.680]** ce genre de choses comme variables de bâche.

**[08:43.680]** Donc, pour le dire encore,

**[08:45.680]** Wyanos, si vous êtes une administrateur de système

**[08:47.680]** de l'application,

**[08:49.680]** qui sait comment installer à la fin une application,

**[08:51.680]** WordPress ou ce genre de choses,

**[08:53.680]** c'est extrêmement simple pour vous

**[08:55.680]** de faire une application pour Wyanos.

**[08:57.680]** Vous avez juste besoin de faire des commandes très courtes,

**[08:59.680]** comme, je veux

**[09:01.680]** enregistrer ce domaine et l'installation de Wyanos.

**[09:03.680]** Et c'est tout. Après, c'est les choses classiques que vous faites.

**[09:05.680]** GIG, clone,

**[09:07.680]** utilisez votre configuration enginx

**[09:09.680]** pour cette application, etc.

**[09:11.680]** Donc, encore une fois,

**[09:13.680]** le point principal de Wyanos,

**[09:15.680]** c'est que c'est le top de la administration du système,

**[09:17.680]** facile à utiliser, facile à extender.

**[09:21.680]** Donc, j'ai déjà dit

**[09:23.680]** beaucoup de features,

**[09:25.680]** mais sur lesquels je n'ai pas parlé.

**[09:27.680]** Nous avons maintenant une intégration

**[09:29.680]** de l'intégration de l'interne.

**[09:31.680]** Nous offrons le DNS

**[09:33.680]** pour trois domaines si vous n'avez pas un.

**[09:37.680]** Nous avons une feature avancée

**[09:39.680]** pour les gens qui veulent modifier Wyanos.

**[09:41.680]** Nous avons des choses que nous appelons

**[09:43.680]** Wyanos Conf, pour la régeneration

**[09:45.680]** de la configuration.

**[09:47.680]** Donc, si nous avons vu que vous modifiez la configuration

**[09:49.680]** que nous nous ensoignons, nous ne serons pas

**[09:51.680]** à la surprener, je vous l'ai juste dit,

**[09:53.680]** c'est le défi de cela.

**[09:55.680]** La même chose, nous avons les hooks.

**[09:57.680]** Donc, pour toute l'opération,

**[09:59.680]** ou une bonne partie de l'opération, vous pouvez utiliser le script avant

**[10:01.680]** ou après si vous voulez

**[10:03.680]** extender Wyanos.

**[10:05.680]** Et encore une fois, si vous ne voulez pas faire

**[10:07.680]** de la même chose, vous n'avez pas besoin.

**[10:09.680]** Nous avons aussi le firewall,

**[10:11.680]** et nous essayons de faire de la bonne

**[10:13.680]** en tant que possible,

**[10:15.680]** pour la sécurité.

**[10:17.680]** Les backups, le monitoring,

**[10:19.680]** comme vous pouvez le voir,

**[10:21.680]** le code est très extensible, les choses

**[10:23.680]** sont en train de se faire.

**[10:25.680]** Donc, c'est ce slide

**[10:27.680]** sur lequel je parle, je ne parle pas

**[10:29.680]** parce que ce n'est pas la partie la plus technique,

**[10:31.680]** mais c'est très important pour nous.

**[10:33.680]** C'est difficile de compter,

**[10:35.680]** mais nous pouvons estimer que nous avons entre

**[10:37.680]** 1000 et 2000 utilisateurs,

**[10:39.680]** des gens très techniques, des gens non techniques,

**[10:41.680]** des gens qui

**[10:43.680]** gèrent juste un groupe de leurs amis,

**[10:45.680]** des gens qui gèrent juste leur propre serveur.

**[10:49.680]** La communauté est très amoureuse et nous l'aiment beaucoup.

**[10:51.680]** Nous voulons

**[10:53.680]** donner plus de pouvoir à cette communauté

**[10:55.680]** pour la permettre

**[10:57.680]** de contribuer plus à Wyanos,

**[10:59.680]** d'être involvés à Wyanos,

**[11:01.680]** et de nous donner des retours.

**[11:03.680]** C'est ce que nous travaillons en ce moment.

**[11:05.680]** Nous avons 20 applications officielles,

**[11:07.680]** c'est en train de se développer.

**[11:09.680]** Il y a 63 applications

**[11:11.680]** communautaires

**[11:13.680]** qui sont écrits,

**[11:15.680]** déclarées, qui ont été en marche

**[11:17.680]** pour un total de deux.

**[11:19.680]** C'est en train de se développer parce que nous avons

**[11:21.680]** fait beaucoup de travail sur l'application.

**[11:23.680]** Encore une fois, c'est très facile pour les gens à faire l'application.

**[11:25.680]** Ils veulent s'inviter à une communauté

**[11:27.680]** pour pouvoir ajouter les choses qu'ils veulent.

**[11:31.680]** Nous sommes collectifs, nous n'avons pas de chef,

**[11:33.680]** ni de leader,

**[11:35.680]** nous sommes en train de se développer,

**[11:37.680]** nous avons nos propres règles.

**[11:39.680]** Nous avons récemment fait une intégration continue

**[11:41.680]** pour l'application pour garantir

**[11:43.680]** que lorsque vous avez un retour

**[11:45.680]** les choses vont fonctionner.

**[11:47.680]** Nous avons fait

**[11:49.680]** une énorme liste de tests pour cela.

**[11:51.680]** C'est notre

**[11:53.680]** récent travail sur cette partie.

**[11:55.680]** Nous avons aussi introduit

**[11:57.680]** un niveau d'application

**[11:59.680]** pour l'application,

**[12:01.680]** parce que l'application est une grande partie de Wyanos,

**[12:03.680]** et nous voulons donner à nos utilisateurs

**[12:05.680]** une indication de ce qu'ils peuvent

**[12:07.680]** attendre pour l'application,

**[12:09.680]** et pour nos développeurs d'application,

**[12:11.680]** un roadmap à suivre

**[12:13.680]** et quelque chose qui les motive.

**[12:15.680]** Ils peuvent juste gagner le niveau

**[12:17.680]** et quand ils atteignent le niveau 6, ils peuvent proposer

**[12:19.680]** l'application pour être officiel.

**[12:23.680]** Notre communauté s'amuse dans un forum

**[12:25.680]** et dans une chambre de XPPH.

**[12:27.680]** C'est assez actif.

**[12:29.680]** Nous avons des translations, mais pas assez.

**[12:31.680]** Si vous parlez

**[12:33.680]** plus en français et en anglais,

**[12:35.680]** venez.

**[12:37.680]** Nous avons le allemand, ce qui est assez bien,

**[12:39.680]** mais qui a un peu plus d'amour.

**[12:41.680]** C'est pareil pour l'espagnol, le portugais,

**[12:43.680]** et chaque autre langue que vous voulez.

**[12:45.680]** Il y a aussi l'indicatif, mais je pense que les gens

**[12:47.680]** qui travaillent sur ce site sont très bons.

**[12:49.680]** Et SADGY, pour beaucoup d'initiatives,

**[12:51.680]** a commencé en France.

**[12:53.680]** Les choses sont un peu difficiles

**[12:55.680]** à extraire de la France,

**[12:57.680]** parce que les Français parlent un anglais très mauvais,

**[12:59.680]** même pire que moi.

**[13:03.680]** Si vous venez à Boyer-Norst,

**[13:05.680]** vous pouvez attendre le français.

**[13:07.680]** Ce n'est pas une maladie.

**[13:09.680]** Mais vous pouvez attendre ce genre de choses.

**[13:11.680]** Nous essayons de les faire plus ouvert

**[13:13.680]** pour les autres, mais c'est un travail

**[13:15.680]** qui prend du temps, surtout parce que

**[13:17.680]** nous touchons des gens qui ne sont pas

**[13:19.680]** extrêmement techniquement servis.

**[13:21.680]** Ceux-ci ne sont pas les gens

**[13:23.680]** qui parlent anglais très bien en France.

**[13:25.680]** Mais nous sommes encore très ouvert

**[13:27.680]** pour les autres, pour la communauté.

**[13:31.680]** Pour vous dire,

**[13:33.680]** Boyer-Norst, comme je vous l'ai dit,

**[13:35.680]** est un filet à faire la gestion du système

**[13:37.680]** beaucoup plus facilement.

**[13:39.680]** Nous sommes connectés à beaucoup de projets.

**[13:41.680]** La première, c'est la prochaine discussion

**[13:43.680]** que je ne parle pas de.

**[13:45.680]** C'est la façon de distribuer Boyer-Norst

**[13:47.680]** avec du matériel,

**[13:49.680]** un peu comme Freedom Box, mais pas exactement

**[13:51.680]** comme Freedom Box.

**[13:53.680]** La Fédération de la Société de l'IP,

**[13:55.680]** nous nous demandons de pouvoir utiliser

**[13:57.680]** Boyer-Norst pour vous donner un paquet

**[13:59.680]** pour créer votre propre IP très facilement.

**[14:01.680]** Framasoft et Chaton,

**[14:03.680]** ce talk a été fait auparavant.

**[14:05.680]** Chaton est le collectif de personnes

**[14:07.680]** qui font la gestion de la

**[14:09.680]** free software.

**[14:11.680]** J'ai vu une personne en free

**[14:13.680]** qui disait qu'elle utilisait Boyer-Norst.

**[14:15.680]** Je pense que je suis allé

**[14:17.680]** en cette direction.

**[14:19.680]** Boyer-Norst parle aussi de

**[14:21.680]** la façon de s'éloigner de Boyer-Norst

**[14:23.680]** et de repliquer Framasoft pour vous

**[14:25.680]** ou pour un groupe de amis.

**[14:27.680]** Les choses sont au début,

**[14:29.680]** c'est en discussion, ce n'est pas en garantie

**[14:31.680]** mais pour vous donner une idée,

**[14:33.680]** c'est la façon de commencer à se ressembler

**[14:35.680]** à quelqu'un d'un composant de core

**[14:37.680]** sur comment on peut faire ce genre de choses.

**[14:41.680]** Installation, Debian,

**[14:43.680]** et vous savez le script, vous avez le script,

**[14:45.680]** ISO, Raspberry Pi, ce genre de choses,

**[14:47.680]** comme vous pouvez l'expecter.

**[14:49.680]** Et la chose que nous voulons faire

**[14:51.680]** c'est un Homo, il y a beaucoup de choses à faire.

**[14:53.680]** Nous avons besoin d'aide,

**[14:55.680]** nous avons besoin d'aide dans beaucoup de sujets.

**[14:57.680]** Comme je vous l'ai dit,

**[14:59.680]** nous avons une communauté très amoureuse.

**[15:01.680]** Nous essayons d'être une équipe très amoureuse,

**[15:03.680]** sans avoir de fun en faisant ça.

**[15:05.680]** Nous sommes tous volontiers,

**[15:07.680]** nous ne sommes pas là pour se tuer,

**[15:09.680]** mais nous c'est tous en train de croire que ce sont des choses importantes à faire.

**[15:11.680]** Comme je l'ai dit,

**[15:13.680]** Backend, Python,

**[15:15.680]** Lua si vous voulez travailler sur VSSO,

**[15:17.680]** Fronted, HTML, JS.

**[15:19.680]** C'est le genre de choses

**[15:21.680]** où vous pouvez faire un bon impact.

**[15:23.680]** L'application, je vous l'ai juste vu, Bash.

**[15:25.680]** Sécurité, si vous aimez la sécurité en code review,

**[15:27.680]** j'ai une partie du code que je veux que les gens regardent.

**[15:31.680]** L'infrastructure,

**[15:33.680]** nous avons une tâche de construction de Debian,

**[15:35.680]** c'est quelque chose qui n'est pas très facile à endurer.

**[15:37.680]** Donc si vous connaissez ce genre de choses,

**[15:39.680]** vous le voudrez.

**[15:41.680]** Nous avons des codes rubis qui se trouvent autour,

**[15:43.680]** donc si vous aimez rubis.

**[15:45.680]** Et la communauté, encore une fois,

**[15:47.680]** la translation, la documentation,

**[15:49.680]** c'est le 20% que nous,

**[15:51.680]** les développeurs, ne pouvons pas faire.

**[15:53.680]** Nous faisons le plus de 80%,

**[15:55.680]** mais ce sont les 20%

**[15:57.680]** qui font une différence vraie pour les autres.

**[15:59.680]** Et nous voulons faire une différence

**[16:01.680]** pour les autres. Donc si vous aimez ce genre de choses,

**[16:03.680]** nous vous en ferez. Nous sommes très open à cela.

**[16:07.680]** Et oui, nous avons un test de la bata.

**[16:09.680]** Donc si vous voulez tester, la bata ressemble à

**[16:11.680]** pas vraiment la bata,

**[16:13.680]** mais juste assurez-vous que dans votre

**[16:15.680]** spéciale cage, les choses ne vont pas se brûler,

**[16:17.680]** parce que nous faisons beaucoup

**[16:19.680]** de code reviews, beaucoup de tests,

**[16:21.680]** avant de merger tout dans la bata.

**[16:23.680]** Donc ce n'est pas vraiment la bata.

**[16:25.680]** Et juste pour terminer,

**[16:27.680]** ici est le lien des choses qui vous intéresseront.

**[16:29.680]** Nous avons un Réalizer,

**[16:31.680]** une chambre de XMPPD.

**[16:33.680]** Donc si vous voulez nous rejoindre,

**[16:35.680]** venez juste nous abonner.

**[16:37.680]** Et ce sont les autres liens

**[16:39.680]** qui vous intéresseront.

**[16:41.680]** Merci pour votre temps.

**[16:43.680]** Vous avez des questions ?

**[16:57.650]** Bien.

**[17:04.960]** Non, pas maintenant.

**[17:06.960]** Donc, nous voulons faire nos outils

**[17:08.960]** en package de Debian ?

**[17:10.960]** Donc les cores de Wynos, de Wynos Core and Main Interface

**[17:12.960]** et d'autres trucs, sont en package de Debian.

**[17:14.960]** Nous avons notre propre repository

**[17:16.960]** de Debian et nous nous battons les choses

**[17:18.960]** nous-même. Nous n'avons pas encore planifié

**[17:20.960]** d'être intégrés complètement en Debian.

**[17:22.960]** Parce que ce n'est pas le genre de

**[17:24.960]** chose que l'équipe actuelle est capable de faire.

**[17:26.960]** Et pas le genre de chose que nous

**[17:28.960]** voulons faire parce que nous avons un cycle de rétabli

**[17:30.960]** très court maintenant.

**[17:32.960]** Chaque 2 mois, 3 mois, quelque chose comme ça.

**[17:34.960]** Donc ce n'est pas le genre de chose que nous voulons faire maintenant.

**[17:36.960]** Peut-être plus tard.

**[17:42.700]** Qu'est-ce que votre stratégie pour les backups ?

**[17:44.700]** Vous essayez de les pousser dans le cloud

**[17:46.700]** ou sur des dispositifs USB ?

**[17:48.700]** Où voulez-vous mettre les backups ?

**[17:50.700]** Alors,

**[17:52.700]** quelle est notre stratégie pour les backups ?

**[17:54.700]** Les backups sont en fait un sujet très compliqué.

**[17:56.700]** Maintenant, nous ne générons qu'un

**[17:58.700]** zip file que vous obtenez avec tout votre truc.

**[18:00.700]** Ce n'est pas optimal.

**[18:02.700]** Maintenant, le outil que tout le monde utilise

**[18:04.700]** pour faire des backups est appelé Borg.

**[18:06.700]** Borg backup.

**[18:08.700]** Nous voulons l'intégrer directement dans l'Ui

**[18:10.700]** Wynost. Donc vous savez, c'est un backup

**[18:12.700]** de SSH avec des duplications,

**[18:14.700]** l'encryption et ce genre de choses.

**[18:16.700]** Très bien fait.

**[18:18.700]** C'est l'idée maintenant.

**[18:20.700]** Mais backup, vous savez,

**[18:22.700]** backup n'est pas si dur. Restaurement

**[18:24.700]** est très très dur.

**[18:26.700]** Vous savez, tout le monde regarde

**[18:28.700]** ce que nous avons fait la semaine dernière.

**[18:30.700]** Donc, c'est ce genre de choses

**[18:32.700]** qu'on a besoin de penser beaucoup

**[18:34.700]** et de faire beaucoup d'expérimentations

**[18:36.700]** pour les faire bien.

**[18:38.700]** Mais oui.

**[18:40.700]** Donc, c'est notre stratégie actuelle,

**[18:42.700]** et nous travaillons sur cela.

**[18:49.410]** Est-ce qu'il y a quelqu'un qui a une autre question ?

**[18:51.410]** Oui ?

**[18:53.410]** Quelles sont les dépendances

**[18:55.410]** d'une application ?

**[18:57.410]** Je peux la lire dans n'importe quelle langue ?

**[18:59.410]** Alors, quelle est la dépendance

**[19:01.410]** d'une application ?

**[19:03.410]** Donc, maintenant, c'est juste

**[19:05.410]** exécuter un fil.

**[19:07.410]** Donc, techniquement, vous pouvez la lire

**[19:09.410]** dans une autre langue que dans Bash.

**[19:11.410]** Nous choisissons à utiliser BashScript

**[19:13.410]** par défaut parce que c'est la meilleure

**[19:15.410]** façon de faire que les gens entrent dans une application.

**[19:17.410]** Nous avons des prototypes

**[19:19.410]** pour l'utilisation de l'application.

**[19:21.410]** C'est assez extensible.

**[19:23.410]** Nous sommes open à ce genre de discussions.

**[19:25.410]** Vous pouvez venir

**[19:27.410]** si vous voulez faire ça d'une autre façon.

**[19:29.410]** Oui ?

**[19:31.410]** Si j'avais déjà un serveur d'email

**[19:33.410]** sur un host, et que je devais

**[19:35.410]** faire un serveur sur un autre host,

**[19:37.410]** et que je voulais intégrer les choses,

**[19:39.410]** ce serait très facile.

**[19:41.410]** Mais, vous savez ce que je veux dire ?

**[19:43.410]** Si j'installerais

**[19:45.410]** sur un serveur et que je le manageais

**[19:47.410]** sur un autre serveur ?

**[19:49.410]** Donc, la question est

**[19:51.410]** pouvez-vous utiliser YNOS

**[19:53.410]** sur un serveur et le managerer sur un autre serveur ?

**[19:55.410]** Non. Maintenant, YNOS

**[19:57.410]** est un très fin

**[19:59.410]** de la main pour faire les choses

**[20:01.410]** communes que vous ferez.

**[20:03.410]** Nous avons d'autres choses à faire

**[20:05.410]** et ce n'est pas le genre de choses

**[20:07.410]** que nous regardons maintenant.

**[20:09.410]** Mais, vous savez, les choses sont ouvertes,

**[20:11.410]** donc si vous voulez faire ce genre de choses,

**[20:13.410]** vous pouvez venir nous parler.

**[20:19.950]** Une autre question ?

**[20:24.260]** Oui ?

**[20:26.260]** Est-ce qu'il y a un roadmap

**[20:28.260]** pour porter l'application de Framasoft

**[20:30.260]** à la north ?

**[20:32.260]** Oui, il y a un roadmap

**[20:34.260]** dans RedMine qui veut le faire.

**[20:36.260]** Nous avons déjà

**[20:38.260]** beaucoup de pourcentage de ça.

**[20:40.260]** Je peux essayer de le regarder,

**[20:42.260]** mais je ne sais pas si ça va marcher.

**[20:44.260]** Et c'est RedMine,

**[20:46.260]** et RedMine n'est pas

**[20:48.260]** toujours très heureux.

**[20:50.260]** Donc, application,

**[20:52.260]** issue.

**[20:54.260]** Mais c'est un vrai...

**[20:56.260]** Oui, c'est un vrai roadmap

**[20:58.260]** pour porter l'application

**[21:01.570]** de Framasoft à la north.

**[21:03.570]** Nous avons 13 applications

**[21:05.570]** sur 31

**[21:07.570]** en ce moment.

**[21:09.570]** Et nous voulons

**[21:11.570]** porter l'application

**[21:13.570]** de Framasoft

**[21:15.570]** à la north, et Framasoft

**[21:17.570]** est aussi intéressé par ça.

**[21:19.570]** Et ils veulent donner

**[21:21.570]** une demi- journée

**[21:23.570]** ou une journée

**[21:25.570]** par semaine pour regarder

**[21:27.570]** qui n'est pas là, qui est administrateur de VCSM

**[21:29.570]** et qui veut faire ce genre de choses.

**[21:31.570]** Donc, oui,

**[21:33.570]** c'est l'unique idée.

**[21:35.570]** Si on réussit à synchroniser avec Framasoft,

**[21:37.570]** ça va être que vous voulez repliquer

**[21:39.570]** Framasoft à votre place,

**[21:41.570]** vous pouvez utiliser la north pour une petite communauté.

**[21:46.510]** Oui ?

**[21:51.970]** Donc, la liste d'applications que vous avez vu

**[21:53.970]** au début est juste

**[21:55.970]** en dessin en dessin sur notre serveur.

**[21:57.970]** Donc, j'ai juste pris le log

**[21:59.970]** sur Apache et j'ai juste pris 2 jours

**[22:01.970]** et j'ai juste sorti unique sur les adresses IP.

**[22:03.970]** Et ça a l'air comme 1 600

**[22:05.970]** ou quelque chose comme ça.

**[22:07.970]** Mais les choses sont vraiment en train de se faire.

**[22:09.970]** Et nous n'est pas vraiment intéressé

**[22:11.970]** à faire des espions à notre serveur.

**[22:13.970]** Ce n'est pas vraiment le genre de chose que nous voulons faire.

**[22:15.970]** Oui ?

**[22:17.970]** Ma question est un peu

**[22:19.970]** dans le contexte de la question précédente.

**[22:23.730]** Si j'avais déjà

**[22:25.730]** quelque chose qui se passe sur l'adresse IP

**[22:27.730]** et que j'installe une host

**[22:29.730]** à côté de ça,

**[22:31.730]** je ferais une virtual host

**[22:33.730]** et j'ai aussi utilisé plusieurs

**[22:35.730]** certifications de celles.

**[22:37.730]** Quels sont ces certifications ?

**[22:39.730]** Si j'ai compris correctement,

**[22:41.730]** la question est si ça va faire une virtual host

**[22:43.730]** et si ça va se battre

**[22:45.730]** avec des installations déjà existantes ?

**[22:47.730]** Oui, je pense

**[22:49.730]** que ça dépend vraiment de...

**[22:51.730]** Est-ce que vous ne allez pas se battre avec

**[22:53.730]** mes installations déjà existantes ?

**[22:55.730]** Il y a assez de chances,

**[22:57.730]** ça dépend vraiment de ce que vous avez fait.

**[22:59.730]** Par exemple, si vous utilisez Apache,

**[23:01.730]** Proxy, Apache,

**[23:03.730]** et Nginx, parce que nous utilisons Nginx,

**[23:05.730]** et vous devez juste créer un truc dans l'SSO

**[23:07.730]** pour dire à l'SSO, ne prenez

**[23:09.730]** pas soin de ça.

**[23:11.730]** Il y a une façon de mettre Wynos

**[23:13.730]** dans la version,

**[23:15.730]** mais cela a été pensé à la fin,

**[23:17.730]** de ne pas prendre partie de votre système

**[23:19.730]** mais de faire la première installation

**[23:21.730]** après que vous la customisez.

**[23:23.730]** Mais si vous le voulez, on peut

**[23:25.730]** en parler, voir si c'est possible.

**[23:29.300]** Oui ?

**[23:33.570]** Vous pouvez ajouter des services

**[23:38.930]** et des outils

**[23:42.400]** sur le niveau de sécurité ?

**[23:44.400]** Et si oui,

**[23:46.400]** quelle est la gouvernance

**[23:48.400]** autour de cette reconfiguration ?

**[23:50.400]** Vous ajoutez de l'assurance ?

**[23:52.400]** La question est si nous ajoutons

**[23:54.400]** de l'assurance à l'outil

**[23:56.400]** que nous packageons dans Wynos.

**[23:58.400]** C'est l'adresse

**[24:00.400]** à l'avanceur de l'application.

**[24:02.400]** Nous avons écrit

**[24:04.400]** la specification,

**[24:06.400]** nous avons dit que nous voulions

**[24:08.400]** une bonne assurance,

**[24:10.400]** mais pour le moment,

**[24:12.400]** ce sont des pratiques classiques

**[24:14.400]** d'unique, par application,

**[24:16.400]** par application,

**[24:18.400]** par file pour PHP,

**[24:20.400]** parce que PHP,

**[24:22.400]** ce genre de choses.

**[24:24.400]** Nous n'avons pas eu de

**[24:26.400]** froid avec AppArm,

**[24:28.400]** ou S-Linux, ce genre de choses.

**[24:30.400]** Par exemple,

**[24:32.400]** il y a une affichage

**[24:42.910]** dans ce cas,

**[24:44.910]** si quelque chose est dangereux,

**[24:46.910]** s'il y a une question sérieuse,

**[24:48.910]** une vulnérabilité sérieuse,

**[24:50.910]** est-il un moyen unifié

**[24:52.910]** pour Wynos

**[24:54.910]** d'avoir l'information

**[24:56.910]** et de permettre

**[24:58.910]** à ces utilisateurs

**[25:00.910]** qui ne sont pas spécialistes

**[25:02.910]** à réagir ?

**[25:04.910]** Très rapidement.

**[25:06.910]** La question était si il y a

**[25:08.910]** une vulnérabilité dans une application,

**[25:10.910]** comment informons-nous

**[25:12.910]** notre utilisateur et comment endorons-nous la situation ?

**[25:14.910]** Il y a une affichage

**[25:16.910]** qui dit que pour la sécurité

**[25:18.910]** il faut qu'on augmente ce package

**[25:20.910]** de cette manière.

**[25:22.910]** Nous avons le droit

**[25:24.910]** de modifier chaque application

**[25:26.910]** qui est maintenie par certains,

**[25:28.910]** mais quand il y a la sécurité,

**[25:30.910]** nous faisons la modification dès le possible.

**[25:34.740]** Désolé, le temps est up.

**[25:36.740]** Je suis supposé être

**[25:38.740]** un manager de développement,

**[25:40.740]** mais je n'ai pas besoin de ça.

**[25:42.740]** Merci.

