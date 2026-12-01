# English translation — FOSDEM 2017 YunoHost talk (Laurent Peuch)

Translated from the French machine transcript (`TRANSCRIPT.md`, faster-whisper
medium int8, unreviewed). The talk was delivered in French. Where the speech
recognizer garbled names or terms, obvious ones were normalized (YunoHost,
CLI, LDAP, XMPP, AppArmor, SELinux, beta); uncertain reconstructions are
marked `[?]`. The French original remains authoritative: `TRANSCRIPT.md`.

Original video: https://video.fosdem.org/2017/AW1.125/yunohost.mp4

**[00:00.110]** Hello everyone, thanks for being here.

**[00:03.110]** I'm going to give you a presentation of what you know,

**[00:06.110]** which we can very quickly summarize

**[00:08.110]** as system administration for all,

**[00:10.110]** or self-hosting for all.

**[00:12.110]** This talk is going to be a bit technical,

**[00:15.110]** maybe a bit more than the other one,

**[00:17.110]** but I gave a talk for the general public. [lit. "for the four" — likely "pour tous les publics"]

**[00:20.110]** I hope that will be okay for you.

**[00:22.110]** Very briefly, I am a developer on the project, [tech]

**[00:26.110]** I am not a system administrator,

**[00:28.110]** but maybe my key point is that I come from a political background

**[00:31.110]** around privacy, net neutrality,

**[00:34.110]** and I was involved in that kind of thing with La Quadrature du Net,

**[00:37.110]** a citizens' group that fought on these issues for years.

**[00:42.110]** But before explaining to you why you know it [i.e. what YunoHost is],

**[00:44.110]** I'm going to give you a very short history

**[00:46.110]** of how YunoHost began,

**[00:48.110]** because I think it's the best way to understand

**[00:50.110]** why it is the way it is today.

**[00:52.110]** In 2011, bdu [?] was setting up his mail service

**[00:56.110]** and Clyd [?], with Alek [?] here, wanted the same.

**[01:00.110]** Clyd is not a system administrator,

**[01:03.110]** but bdu is a system administrator,

**[01:05.110]** and they realized that replicating this kind of setup

**[01:08.110]** was very hard and a lot of work at the time.

**[01:11.110]** So, like all good developers,

**[01:13.110]** Clyd started writing a solution.

**[01:16.110]** They made the first version in 2012

**[01:20.110]** and from that point on,

**[01:22.110]** the features kept growing and growing.

**[01:24.110]** So from mail, to XMPP,

**[01:27.110]** to managing several domains,

**[01:29.110]** to the app part,

**[01:31.110]** which is just scratching the surface… [garbled segment]

**[01:44.150]** But it's important to know that these kinds of people,

**[01:47.110]** and in France,

**[01:48.110]** we live in a very political context

**[01:51.110]** around this kind of development.

**[01:53.110]** There are a lot of organizations you see here,

**[01:55.110]** some of them presenting today,

**[01:57.110]** and the government has been very aggressive

**[02:00.110]** against this kind of thing,

**[02:02.110]** against the Internet.

**[02:03.110]** So self-hosting, surveillance, privacy,

**[02:07.110]** are a political context in France

**[02:09.110]** in the free software community for a long time,

**[02:12.110]** and YunoHost was developed in that context.

**[02:15.110]** But what is YunoHost?

**[02:17.110]** For you, I think,

**[02:20.110]** the YunoHost admin system will look like this,

**[02:23.110]** or a CLI interface. [key interface]

**[02:25.110]** This is the YunoHost admin interface.

**[02:28.110]** You can see part of the features

**[02:30.110]** that I just put in for you.

**[02:31.110]** You can manage users.

**[02:32.110]** Each user gets their own email account by default.

**[02:35.110]** Several domains, installed applications,

**[02:38.110]** chat is integrated.

**[02:39.110]** You see, it's really like

**[02:41.110]** the common system administration tasks

**[02:44.110]** that you do anyway.

**[02:45.110]** This is just to show you the list

**[02:47.110]** of applications we have.

**[02:48.110]** So we have a solution for most of the common

**[02:51.110]** uses that you can find on the Internet.

**[02:54.110]** Not all of them are here.

**[02:56.110]** The list is not very interesting right now,

**[02:58.110]** but just to give you an idea.

**[02:59.110]** A calendar, a wiki, a cloud.

**[03:01.110]** We just set up the Nextcloud

**[03:03.110]** file sharing, the forum,

**[03:04.110]** that kind of thing, the chats.

**[03:06.110]** And just to give you an idea

**[03:08.110]** of how easy it is to use,

**[03:11.110]** this is just installing an application.

**[03:13.110]** You just say you want to name it like this.

**[03:16.110]** I'll just pick the domain,

**[03:17.110]** the domain I have,

**[03:19.110]** the domain and subdomain are the same thing.

**[03:21.110]** And I'll just pick the installation path

**[03:23.110]** and then these are the custom options for the application.

**[03:26.110]** And you click install and it's done.

**[03:31.110]** And just a few advanced features we have.

**[03:33.110]** Just to give you an idea,

**[03:35.110]** the diagnosis, the monitoring is very important.

**[03:37.110]** And then, you can also use

**[03:39.110]** the diagnosis — the monitoring is very simple for now —

**[03:42.110]** the firewall, the common things you find in system administration.

**[03:47.110]** And, last but not least,

**[03:49.110]** for most users,

**[03:51.110]** for whom you have SSO [signed in once],

**[03:53.110]** you only sign in once

**[03:55.110]** and you get a nice interface with a big button

**[03:57.110]** giving you all the applications

**[03:59.110]** without having to log in again.

**[04:01.110]** So that is what you know [what YunoHost is].

**[04:03.110]** And before moving to the next topic,

**[04:05.110]** I just want to rephrase it like this.

**[04:08.110]** YunoHost is a thin layer

**[04:10.110]** on top of the system administration

**[04:12.110]** that you would do most of the time.

**[04:14.110]** The things you would do by hand

**[04:16.110]** are now done by YunoHost.

**[04:18.110]** And YunoHost is extensible if you need it.

**[04:23.110]** And it's for both the technical users

**[04:25.110]** who want to change things that are not done

**[04:27.110]** the way we do them,

**[04:29.110]** down to the other users

**[04:31.110]** who are not technical experts

**[04:34.110]** in this situation.

**[04:36.110]** We have several users

**[04:38.110]** who have never opened

**[04:40.110]** a terminal to use YunoHost.

**[04:42.110]** They still have a tech-savvy friend

**[04:44.110]** in case things go wrong,

**[04:46.110]** but they have several. [i.e. plenty]

**[04:48.110]** For example, Puyu [?],

**[04:50.110]** who did the talk about Framasoft,

**[04:52.110]** has never opened a terminal

**[04:54.110]** to manage a YunoHost server.

**[04:56.110]** Now I'm going to take you

**[04:58.110]** a bit into the core of YunoHost,

**[05:00.110]** how things work,

**[05:02.110]** so you understand —

**[05:04.110]** one of the key points of YunoHost

**[05:06.110]** is that everything you do in the web

**[05:08.110]** admin interface, you can do

**[05:10.110]** in the command-line interface.

**[05:12.110]** This is just a very simple example,

**[05:14.110]** the domains I have on this box, [this application]

**[05:16.110]** the same thing in the CLI interface.

**[05:18.110]** You have a command you call

**[05:20.110]** `yunohost domain list` — list of commands,

**[05:22.110]** and here, this is just list.

**[05:24.110]** You have all these operations,

**[05:26.110]** so you are not locked

**[05:28.110]** into the web interface.

**[05:30.110]** You can do things

**[05:32.110]** and that's it,

**[05:34.110]** because the way we program

**[05:36.110]** YunoHost is extremely simple,

**[05:38.110]** actually. It looks a bit

**[05:40.110]** like a simple web framework.

**[05:42.110]** We just define an entry point,

**[05:44.110]** so this is the domain list,

**[05:46.110]** and we declare it in another place

**[05:48.110]** as an entry point of both the REST API

**[05:50.110]** and the CLI interface.

**[05:52.110]** And that's all.

**[05:54.110]** And so we can extend YunoHost very easily

**[05:56.110]** because the design is very loose,

**[05:58.110]** very autogenous. [autogestionnel]

**[06:00.110]** And so you get the idea,

**[06:02.110]** these are all

**[06:04.110]** the YunoHost modules

**[06:06.110]** which are simply Python files

**[06:08.110]** with a simple function definition

**[06:10.110]** and which give you a list of actions

**[06:12.110]** that you can use afterwards.

**[06:14.110]** So that makes a very simple design

**[06:16.110]** and very extensible.

**[06:20.110]** And to continue

**[06:22.110]** in the architecture,

**[06:24.110]** to give you an idea of

**[06:26.110]** how YunoHost is made.

**[06:28.110]** This is the thing we do.

**[06:30.110]** In green, this is the interface for the user. [joueur→utilisateur]

**[06:32.110]** And YunoHost is this.

**[06:34.110]** This is the code that we bring you.

**[06:36.110]** It's a simple Python thing,

**[06:38.110]** simple code that will manage your server

**[06:40.110]** and perform the operation you ask it to do.

**[06:42.110]** So you know [there are] two entry points,

**[06:44.110]** the Python CLI interface, the REST API.

**[06:46.110]** So for the user, these are two kinds of actions.

**[06:48.110]** And the single sign-on

**[06:50.110]** was designed as a Lua module for NGINX.

**[06:54.110]** So for NGINX, you can extend it

**[06:56.110]** by programming in Lua,

**[06:58.110]** you are guaranteed that you will get

**[07:00.110]** all the requests that come to your server.

**[07:02.110]** So it's a very good guarantee

**[07:04.110]** of having an effective SSO.

**[07:06.110]** And each application,

**[07:08.110]** depending on the configuration,

**[07:10.110]** has its requests filtered

**[07:12.110]** by the SSO, so you're covered there.

**[07:14.110]** And the SSO is done using LDAP,

**[07:16.110]** like everyone else.

**[07:18.110]** And each user in that database

**[07:20.110]** gets an email and an XMPP account.

**[07:22.110]** And to continue, I'm going to give you an idea

**[07:25.680]** of how YunoHost is made

**[07:27.680]** by looking at the apps.

**[07:31.680]** Some people understand "app"

**[07:33.680]** as a package, like a Debian package,

**[07:35.680]** but it's about the same thing.

**[07:37.680]** An app is more like a wrapper

**[07:39.680]** that provides things like configuration,

**[07:41.680]** installation, repair, upgrade

**[07:43.680]** and that kind of thing.

**[07:45.680]** And again, YunoHost

**[07:47.680]** has a very simple design for this.

**[07:49.680]** The app is small:

**[07:51.680]** there is a manifest.json in which

**[07:53.680]** you describe the application,

**[07:55.680]** so you name that kind of thing,

**[07:57.680]** and you list the arguments

**[07:59.680]** that you want to receive when installing the application.

**[08:01.680]** I hope that's fairly easy to read. [sufficient for you to read]

**[08:03.680]** And you get your manifest.json,

**[08:05.680]** you get a scripts folder

**[08:07.680]** in which

**[08:09.680]** you put several shell scripts:

**[08:11.680]** install, remove, upgrade [un mandat→upgrade?], the others are optional, but

**[08:13.680]** I recommend them

**[08:15.680]** to you, because once you have changed your application,

**[08:17.680]** the app's upgrade

**[08:19.680]** and backup/restore are very cool too.

**[08:23.680]** To dig in a bit,

**[08:25.680]** this is

**[08:27.680]** how it works.

**[08:29.680]** The application install interface,

**[08:31.680]** I already showed you before,

**[08:33.680]** you know, the name, the domain, etc.

**[08:35.680]** and that kind of thing.

**[08:37.680]** That comes from your manifest.json,

**[08:39.680]** and your install script will just receive

**[08:41.680]** these things as shell variables.

**[08:43.680]** So, to say it again,

**[08:45.680]** YunoHost: if you are a system administrator

**[08:47.680]** or an app

**[08:49.680]** who knows how to install WordPress by hand [à la fin→WordPress]

**[08:51.680]** or that kind of thing,

**[08:53.680]** it is extremely simple for you

**[08:55.680]** to make an app for YunoHost.

**[08:57.680]** You just need to do very short commands,

**[08:59.680]** like, I want

**[09:01.680]** to register this domain with the YunoHost install.

**[09:03.680]** And that's it. After that, it's the classic things you do.

**[09:05.680]** Git clone,

**[09:07.680]** write your NGINX configuration

**[09:09.680]** for this application, etc.

**[09:11.680]** So, once again,

**[09:13.680]** the main point of YunoHost

**[09:15.680]** is that it is the top of system administration:

**[09:17.680]** easy to use, easy to extend.

**[09:21.680]** So, I already mentioned

**[09:23.680]** a lot of features,

**[09:25.680]** but which I haven't talked about.

**[09:27.680]** We now have

**[09:29.680]** DynHost integration. [de l'interne→DynHost?]

**[09:31.680]** We offer DNS

**[09:33.680]** for three domains if you don't have one.

**[09:37.680]** We have an advanced feature

**[09:39.680]** for people who want to modify YunoHost.

**[09:41.680]** We have things we call

**[09:43.680]** YunoHost-Conf, for configuration

**[09:45.680]** regeneration.

**[09:47.680]** So if we detect that you modified the configuration

**[09:49.680]** that we manage, we won't

**[09:51.680]** surprise you — I just told you,

**[09:53.680]** that's what this feature is for. [le défi de cela]

**[09:55.680]** Same thing, we have the hooks.

**[09:57.680]** So for every operation,

**[09:59.680]** or a good part of the operations, you can run a script before

**[10:01.680]** or after if you want

**[10:03.680]** to extend YunoHost.

**[10:05.680]** And again, if you don't want to

**[10:07.680]** do that, you don't need to.

**[10:09.680]** We also have the firewall,

**[10:11.680]** and we try to do it properly

**[10:13.680]** as much as possible,

**[10:15.680]** for security.

**[10:17.680]** Backups, monitoring —

**[10:19.680]** as you can see,

**[10:21.680]** the code is very extensible, things

**[10:23.680]** are being worked on.

**[10:25.680]** So, this is the slide

**[10:27.680]** I won't talk much about — I'm not going to talk

**[10:29.680]** because it's not the most technical part,

**[10:31.680]** but it's very important to us.

**[10:33.680]** It's hard to count,

**[10:35.680]** but we estimate that we have between

**[10:37.680]** 1000 and 2000 users,

**[10:39.680]** very technical people, non-technical people,

**[10:41.680]** people who

**[10:43.680]** just run a server for their group of friends,

**[10:45.680]** people who just run their own server.

**[10:49.680]** The community is very loving and we love it a lot. [friendly]

**[10:51.680]** We want

**[10:53.680]** to empower that community more

**[10:55.680]** to allow it

**[10:57.680]** to contribute more to YunoHost,

**[10:59.680]** to be involved in YunoHost,

**[11:01.680]** and to give us feedback.

**[11:03.680]** That's what we're working on right now.

**[11:05.680]** We have 20 official applications,

**[11:07.680]** it's growing.

**[11:09.680]** There are 63 community

**[11:11.680]** applications

**[11:13.680]** that are written,

**[11:15.680]** declared, that have been tested

**[11:17.680]** for a total of two hundred. [deux→200?]

**[11:19.680]** It's growing because we have

**[11:21.680]** done a lot of work on the app system.

**[11:23.680]** Again, it's very easy for people to make apps.

**[11:25.680]** We want to invite the community

**[11:27.680]** so they can add the things they want.

**[11:31.680]** We are a collective, we have no boss,

**[11:33.680]** no leader,

**[11:35.680]** we are growing,

**[11:37.680]** we have our own rules.

**[11:39.680]** We recently built a continuous integration

**[11:41.680]** for the apps to guarantee

**[11:43.680]** that when you get a [new] version

**[11:45.680]** things will work.

**[11:47.680]** We made

**[11:49.680]** a huge test suite for this.

**[11:51.680]** That's our

**[11:53.680]** recent work on that part.

**[11:55.680]** We also introduced

**[11:57.680]** an application level

**[11:59.680]** system for the apps,

**[12:01.680]** because the apps are a big part of YunoHost,

**[12:03.680]** and we want to give our users

**[12:05.680]** an indication of what they can

**[12:07.680]** expect from an application,

**[12:09.680]** and to give our app developers

**[12:11.680]** a roadmap to follow

**[12:13.680]** and something that motivates them.

**[12:15.680]** They can just level up,

**[12:17.680]** and when they reach level 6 they can propose

**[12:19.680]** the application to become official.

**[12:23.680]** Our community hangs out in a forum

**[12:25.680]** and in an XMPP room.

**[12:27.680]** It's quite active.

**[12:29.680]** We have translations, but not enough.

**[12:31.680]** If you speak

**[12:33.680]** anything other than French and English,

**[12:35.680]** come on over.

**[12:37.680]** We have German, which is quite good,

**[12:39.680]** but could use a bit more love.

**[12:41.680]** Same for Spanish, Portuguese,

**[12:43.680]** and every other language you want.

**[12:45.680]** There's also Hindi [l'indicatif→Hindi?], but I think the people

**[12:47.680]** working on it are very good.

**[12:49.680]** And that grew [SADGY→?], because many initiatives

**[12:51.680]** started in France.

**[12:53.680]** Things are a bit hard

**[12:55.680]** to export out of France,

**[12:57.680]** because French people speak very bad English,

**[12:59.680]** even worse than me.

**[13:03.680]** If you come to YunoHost,

**[13:05.680]** you should expect French.

**[13:07.680]** It's not a disease.

**[13:09.680]** But you should expect that kind of thing.

**[13:11.680]** We're trying to make it more open

**[13:13.680]** to others, but that's work

**[13:15.680]** that takes time, especially because

**[13:17.680]** we reach people who are not

**[13:19.680]** extremely technically skilled. [techniquement servis]

**[13:21.680]** Those are not the people

**[13:23.680]** who speak English very well in France.

**[13:25.680]** But we are still very open

**[13:27.680]** to others, to the community.

**[13:31.680]** To tell you,

**[13:33.680]** YunoHost, as I told you,

**[13:35.680]** is a tool to make system management

**[13:37.680]** much easier.

**[13:39.680]** We are connected to many projects.

**[13:41.680]** The first one is the next talk [la prochaine discussion],

**[13:43.680]** which I'm not going to talk about.

**[13:45.680]** It's a way to distribute YunoHost

**[13:47.680]** with hardware,

**[13:49.680]** a bit like Freedom Box, but not exactly

**[13:51.680]** like Freedom Box.

**[13:53.680]** The French Free Software Society federation [Fédération de la Société de l'IP?],

**[13:55.680]** asked us to be able to use

**[13:57.680]** YunoHost to give you a package

**[13:59.680]** to create your own ISP very easily. [IP→ISP?]

**[14:01.680]** Framasoft and Chatons,

**[14:03.680]** that talk was given earlier.

**[14:05.680]** Chatons is the collective of people

**[14:07.680]** who do the hosting of

**[14:09.680]** free services. [free software]

**[14:11.680]** I saw a person at the free

**[14:13.680]** [stand/talk] who said they were using YunoHost.

**[14:15.680]** I think I went

**[14:17.680]** in that direction.

**[14:19.680]** YunoHost also talks about

**[14:21.680]** how to move away from Big Tech [de YunoHost→?]

**[14:23.680]** and to replicate Framasoft for yourself

**[14:25.680]** or for a group of friends.

**[14:27.680]** Things are early,

**[14:29.680]** it's under discussion, it's not guaranteed,

**[14:31.680]** but just to give you an idea,

**[14:33.680]** this is how we started to look

**[14:35.680]** at what one of our core contributors

**[14:37.680]** thinks about how we can do this kind of thing.

**[14:41.680]** Installation: Debian

**[14:43.680]** and you know the script, you have the script,

**[14:45.680]** ISO, Raspberry Pi, that kind of thing,

**[14:47.680]** as you would expect.

**[14:49.680]** And the thing we want to do

**[14:51.680]** — there is a roadmap [un Homo→roadmap?], there are many things to do.

**[14:53.680]** We need help,

**[14:55.680]** we need help on many topics.

**[14:57.680]** As I told you,

**[14:59.680]** we have a very friendly community.

**[15:01.680]** We try to be a very friendly team,

**[15:03.680]** while having fun doing it. [sans avoir de fun→en ayant]

**[15:05.680]** We are all volunteers,

**[15:07.680]** we are not here to kill ourselves [over work],

**[15:09.680]** but we all believe these are important things to do.

**[15:11.680]** As I said:

**[15:13.680]** backend, Python;

**[15:15.680]** Lua if you want to work on the SSO;

**[15:17.680]** frontend, HTML, JS.

**[15:19.680]** Those are the kinds of areas

**[15:21.680]** where you can make a good impact.

**[15:23.680]** Apps, I just showed you: Bash.

**[15:25.680]** Security — if you like security and code review,

**[15:27.680]** I have part of the code I want people to look at.

**[15:31.680]** Infrastructure:

**[15:33.680]** we have a Debian build task,

**[15:35.680]** that's something that's not very easy to handle.

**[15:37.680]** So if you know that kind of thing,

**[15:39.680]** you'd be wanted.

**[15:41.680]** We have Ruby code lying around,

**[15:43.680]** so if you like Ruby.

**[15:45.680]** And the community: again,

**[15:47.680]** translation, documentation —

**[15:49.680]** that's the 20% that we,

**[15:51.680]** the developers, cannot do.

**[15:53.680]** We do the other 80%,

**[15:55.680]** but it's the 20%

**[15:57.680]** that makes a real difference for others.

**[15:59.680]** And we want to make a difference

**[16:01.680]** for others. So if you like that kind of thing,

**[16:03.680]** we'll welcome you. We're very open to that.

**[16:07.680]** And yes, we have a beta test.

**[16:09.680]** So if you want to test, the beta looks like


**[16:11.680]** not really the beta,

**[16:13.680]** but just make sure that in your

**[16:15.680]** special cage, things don't catch fire,

**[16:17.680]** because we do a lot

**[16:19.680]** of code reviews, a lot of tests,

**[16:21.680]** before merging anything into the beta.

**[16:23.680]** So it's not really the beta.

**[16:25.680]** And just to wrap up,

**[16:27.680]** here are the links to things that will interest you.

**[16:29.680]** We have a forum [R?],

**[16:31.680]** an XMPP room.

**[16:33.680]** So if you want to join us,

**[16:35.680]** just come join us.

**[16:37.680]** And these are the other links

**[16:39.680]** that will interest you.

**[16:41.680]** Thank you for your time.

**[16:43.680]** Any questions?

**[16:57.650]** Well.

**[17:04.960]** No, not right now.

**[17:06.960]** So, do we want to make our tools

**[17:08.960]** into Debian packages?

**[17:10.960]** So the core of YunoHost — YunoHost core and the main interface

**[17:12.960]** and other things — are in Debian packages.

**[17:14.960]** We have our own repository

**[17:16.960]** of Debian and we build the things

**[17:18.960]** ourselves. We have not yet planned

**[17:20.960]** to be fully integrated into Debian.

**[17:22.960]** Because that's not the kind of

**[17:24.960]** thing the current team is able to do.

**[17:26.960]** And not the kind of thing we

**[17:28.960]** want to do because we have a release cycle

**[17:30.960]** that is very short right now.

**[17:32.960]** Every 2 months, 3 months, something like that.

**[17:34.960]** So it's not the kind of thing we want to do now.

**[17:36.960]** Maybe later.

**[17:42.700]** What is your strategy for backups?

**[17:44.700]** Do you try to push them to the cloud

**[17:46.700]** or onto USB drives?

**[17:48.700]** Where do you want backups to go?

**[17:50.700]** So,

**[17:52.700]** what is our strategy for backups?

**[17:54.700]** Backups are actually a very complicated topic.

**[17:56.700]** Right now we just generate a

**[17:58.700]** zip file that you get with all your stuff.

**[18:00.700]** It's not optimal.

**[18:02.700]** Right now, the tool everyone uses

**[18:04.700]** to do backups is called Borg.

**[18:06.700]** Borg backup.

**[18:08.700]** We want to integrate it directly into the YunoHost

**[18:10.700]** UI. So you know, it's a backup

**[18:12.700]** over SSH with de-duplication,

**[18:14.700]** encryption and that kind of thing.

**[18:16.700]** Very well done.

**[18:18.700]** That's the idea right now.

**[18:20.700]** But backup, you know,

**[18:22.700]** backup is not that hard. Restoration

**[18:24.700]** is very, very hard.

**[18:26.700]** You know, everyone looks at

**[18:28.700]** what we did last week.

**[18:30.700]** So this is the kind of thing

**[18:32.700]** we need to think a lot about

**[18:34.700]** and experiment a lot with

**[18:36.700]** to get it right.

**[18:38.700]** But yes.

**[18:40.700]** So that's our current strategy,

**[18:42.700]** and we're working on it.

**[18:49.410]** Does anyone else have a question?

**[18:51.410]** Yes?

**[18:53.410]** What are the dependencies

**[18:55.410]** of an application?

**[18:57.410]** Can I write it in any language?

**[18:59.410]** So, what is the dependency

**[19:01.410]** of an application?

**[19:03.410]** So right now, it's just

**[19:05.410]** running a shell.

**[19:07.410]** So technically, you can write it

**[19:09.410]** in a language other than Bash.

**[19:11.410]** We chose to use Bash script

**[19:13.410]** by default because it's the best

**[19:15.410]** way to get people into making an app.

**[19:17.410]** We have prototypes

**[19:19.410]** for using other languages in apps.

**[19:21.410]** It's quite extensible.

**[19:23.410]** We're open to those discussions.

**[19:25.410]** You can come by

**[19:27.410]** if you want to do it a different way.

**[19:29.410]** Yes?

**[19:31.410]** If I already had a mail server

**[19:33.410]** on one host, and I had to

**[19:35.410]** run a server on another host,

**[19:37.410]** and I wanted to integrate the things,

**[19:39.410]** that would be very easy.

**[19:41.410]** But, you know what I mean?

**[19:43.410]** What if I installed

**[19:45.410]** on one server and managed it

**[19:47.410]** from another server?

**[19:49.410]** So the question is:

**[19:51.410]** can you run YunoHost

**[19:53.410]** on one server and manage it from another server?

**[19:55.410]** No. Right now, YunoHost

**[19:57.410]** is a very thin

**[19:59.410]** layer of hands-on work to do the

**[20:01.410]** common things you would do.

**[20:03.410]** We have other things to do

**[20:05.410]** and this is not the kind of thing

**[20:07.410]** we are looking at right now.

**[20:09.410]** But, you know, things are open,

**[20:11.410]** so if you want to do that kind of thing,

**[20:13.410]** you can come talk to us.

**[20:19.950]** Another question?

**[20:24.260]** Yes?

**[20:26.260]** Is there a roadmap

**[20:28.260]** to port the Framasoft apps

**[20:30.260]** to YunoHost?

**[20:32.260]** Yes, there is a roadmap

**[20:34.260]** in Redmine to do that.

**[20:36.260]** We already have

**[20:38.260]** a large percentage of it.

**[20:40.260]** I can try to find it,

**[20:42.260]** but I don't know if it still works.

**[20:44.260]** And it's in Redmine,

**[20:46.260]** and Redmine is not

**[20:48.260]** always very reliable.

**[20:50.260]** So, app…

**[20:52.260]** issue.

**[20:54.260]** But it's a real…

**[20:56.260]** Yes, it's a real roadmap

**[20:58.260]** to port the apps

**[21:01.570]** from Framasoft to YunoHost.

**[21:03.570]** We have 13 applications

**[21:05.570]** out of 31

**[21:07.570]** right now.

**[21:09.570]** And we want to

**[21:11.570]** port the apps

**[21:13.570]** from Framasoft

**[21:15.570]** to YunoHost, and Framasoft

**[21:17.570]** is also interested in that.

**[21:19.570]** And they want to give

**[21:21.570]** half a day

**[21:23.570]** or a day

**[21:25.570]** per week to look at

**[21:27.570]** who is out there, who is a YunoHost admin

**[21:29.570]** and who wants to do this kind of thing.

**[21:31.570]** So, yes,

**[21:33.570]** that's the idea.

**[21:35.570]** If we manage to sync up with Framasoft,

**[21:37.570]** it will be: if you want to replicate

**[21:39.570]** Framasoft at your place,

**[21:41.570]** you can use YunoHost for a small community.

**[21:46.510]** Yes?

**[21:51.970]** So, the list of applications you saw

**[21:53.970]** at the beginning is just

**[21:55.970]** growing on our server.

**[21:57.970]** So I just took the log

**[21:59.970]** from Apache and I just took 2 days

**[22:01.970]** and I just counted unique IP addresses.

**[22:03.970]** And it looks like 1600

**[22:05.970]** or something like that.

**[22:07.970]** But things are really growing.

**[22:09.970]** And we are not really interested

**[22:11.970]** in spying on our server.

**[22:13.970]** That's not really the kind of thing we want to do.

**[22:15.970]** Yes?

**[22:17.970]** My question is a bit

**[22:19.970]** in the context of the previous question.

**[22:23.730]** If I already had

**[22:25.730]** something running on the IP address

**[22:27.730]** and I installed YunoHost

**[22:29.730]** next to it —

**[22:31.730]** I'd make a virtual host,

**[22:33.730]** and I also used several

**[22:35.730]** certificates for those.

**[22:37.730]** What about those certificates?

**[22:39.730]** If I understood correctly,

**[22:41.730]** the question is: will it create a virtual host

**[22:43.730]** and will it clash

**[22:45.730]** with already existing installations?

**[22:47.730]** Yes, I think

**[22:49.730]** that really depends on…

**[22:51.730]** Will it not clash with

**[22:53.730]** my already existing installations?

**[22:55.730]** There is a good chance,

**[22:57.730]** it really depends on what you have done.

**[22:59.730]** For example, if you use Apache,

**[23:01.730]** you can proxy Apache

**[23:03.730]** to NGINX, because we use NGINX,

**[23:05.730]** and you just need to create a thing in the SSO

**[23:07.730]** to tell the SSO: don't take

**[23:09.730]** care of this one.

**[23:11.730]** There is a way to put YunoHost

**[23:13.730]** in that kind of setup,

**[23:15.730]** but it was designed, in the end,

**[23:17.730]** not to take over your system

**[23:19.730]** but to do the initial installation

**[23:21.730]** before you customize it.

**[23:23.730]** But if you want, we can

**[23:25.730]** talk about it and see if it's possible.

**[23:29.300]** Yes?

**[23:33.570]** Can you add services

**[23:38.930]** and tools

**[23:42.400]** at the security level?

**[23:44.400]** And if so,

**[23:46.400]** what is the governance

**[23:48.400]** around this reconfiguration?

**[23:50.400]** Do you add sandboxing?

**[23:52.400]** The question is whether we add

**[23:54.400]** sandboxing to the tools

**[23:56.400]** that we package in YunoHost.

**[23:58.400]** That's the address

**[24:00.400]** of the app maintainer.

**[24:02.400]** We wrote

**[24:04.400]** the spec,

**[24:06.400]** we said we wanted

**[24:08.400]** good sandboxing,

**[24:10.400]** but for now

**[24:12.400]** these are classic practices:

**[24:14.400]** unique users, per application,

**[24:16.400]** per application,

**[24:18.400]** per PHP-FPM pool,

**[24:20.400]** because PHP,

**[24:22.400]** that kind of thing.

**[24:24.400]** We haven't had

**[24:26.400]** success with AppArmor,

**[24:28.400]** or SELinux, that kind of thing.

**[24:30.400]** For example,

**[24:32.400]** there is an issue…

**[24:42.910]** In that case,

**[24:44.910]** if something is dangerous,

**[24:46.910]** if there is a serious problem,

**[24:48.910]** a serious vulnerability,

**[24:50.910]** is there a unified way

**[24:52.910]** for YunoHost

**[24:54.910]** to get the information

**[24:56.910]** and to allow

**[24:58.910]** those users

**[25:00.910]** who are not specialists

**[25:02.910]** to react?

**[25:04.910]** Very quickly.

**[25:06.910]** The question was: if there is

**[25:08.910]** a vulnerability in an application,

**[25:10.910]** how do we inform

**[25:12.910]** our users and how do we handle the situation?

**[25:14.910]** There is a note

**[25:16.910]** that says that for security

**[25:18.910]** we must update this package

**[25:20.910]** in this way.

**[25:22.910]** We have the right

**[25:24.910]** to modify every application

**[25:26.910]** that is maintained by someone,

**[25:28.910]** but when security is involved,

**[25:30.910]** we make the change as soon as possible.

**[25:34.740]** Sorry, time is up.

**[25:36.740]** I am supposed to be

**[25:38.740]** the session moderator,

**[25:40.740]** but I didn't need one.

**[25:42.740]** Thank you.
