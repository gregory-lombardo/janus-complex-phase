# Un'estensione a fase complessa del modello Janus

## Deplezione di massa negativa, mescolamento retrocausale e un test SPARC della legge di scala della densità di transizione

**Gregory Lombardo**

Ricercatore indipendente

Versione 0.3, 21 dicembre 2026

**Stato: ipotesi di lavoro non validata.** Questo documento formalizza un modello efficace e riporta un primo test quantitativo. Non rivendica una scoperta. La versione a densità universale formulata di seguito è respinta dal test riportato nella sua forma grezza; una legge di scala rivista, dipendente dalla brillanza superficiale, è proposta post hoc e richiede una validazione su un campione indipendente.

## Riassunto

Il modello Janus descrive due settori gravitazionali, uno di massa positiva e uno di massa negativa. Propongo di estendere questa alternativa discreta in una fase continua $\theta(x,t)$. Il settore positivo corrisponde a $\theta=0$, il settore negativo a $\theta=\pi$, e il confine tra essi attraversa $\theta=\pi/2$, formalmente associato a un fattore di massa immaginario. In un'approssimazione newtoniana efficace, una galassia è una lacuna di fase in un fondo negativo: la deplezione locale di massa negativa produce, rispetto al fondo, una densità efficace positiva capace di appiattire una curva di rotazione. Per il profilo $\theta(r)=2\arctan(r/R_\theta)$, la densità efficace è $\delta\rho_\theta=\rho_c/[1+(r/R_\theta)^2]$, matematicamente identica a un alone con nucleo pseudoisotermico, con velocità circolare $v_\theta^2=v_\infty^2[1-\arctan(x)/x]$, $x=r/R_\theta$, e $v_\infty^2=4\pi G\rho_cR_\theta^2$. La stessa fase controlla una miscela di risposte ritardate e anticipate, massima al confine immaginario $\theta=\pi/2$, senza segnalazione controllabile verso il passato. Se $\rho_c$ fosse universale, la relazione barionica di Tully-Fisher implicherebbe $R_\theta\propto M_b^{1/4}$. Testo il modello su 40 galassie SPARC di qualità 1, confrontando componenti di fase, NFW e Burkert con due parametri di alone ciascuna in sei varianti di analisi. Burkert è il migliore dei tre in 22 galassie su 40 nella variante di riferimento, la fase in 13 e NFW in 5. La fase batte NFW in 29 galassie su 40, ma Burkert in sole 18 su 40. Per le 34 galassie il cui raggio di transizione è risolto, la dispersione di $\rho_c$ è 0.536 dex intorno a una mediana di $0.048\,M_\odot\,\mathrm{pc}^{-3}$: la versione a densità universale è quindi respinta nella sua forma grezza. Tuttavia, $\rho_c$ correla con la brillanza superficiale efficace, con pendenza $0.34\pm0.12$ nello spazio log-log. Ciò motiva un'ipotesi di compressione rivista, post hoc, $\rho_c\approx0.057\,(\mathrm{SBeff}/100)^{1/3}\,M_\odot\,\mathrm{pc}^{-3}$, che predice $R_\theta\propto M_b^{1/4}\mathrm{SBeff}^{-1/6}$ e deve ora essere testata, con preregistrazione, sulle restanti galassie SPARC.

**Parole chiave:** modello Janus; massa negativa; curve di rotazione delle galassie; SPARC; alone con nucleo; profilo di Burkert; retrocausalità; relazioni di scala

## 1. Motivazione e posizionamento

Nel modello Janus di Jean-Pierre Petit, ispirato all'idea dell'universo gemello di Andrei Sakharov, la materia positiva e un settore gemello di massa ed energia negative interagiscono gravitazionalmente attraverso due metriche accoppiate [1]. Nell'approssimazione newtoniana, masse dello stesso segno si attraggono e masse di segni opposti si respingono. Le galassie si trovano in lacune del settore negativo, la cui contropressione contribuirebbe al loro confinamento e all'appiattimento delle loro curve di rotazione esterne.

La novità proposta qui non è la massa negativa in sé. Consiste nel sostituire l'alternativa binaria positivo-o-negativo con una fase continua,

$$e^{i\theta}=\cos\theta+i\sin\theta. \tag{1}$$

Il passaggio da positivo a negativo diventa una rotazione di $\pi$, che attraversa necessariamente valori immaginari. L'analogia matematica non è una prova fisica. Diventa interessante solo se la fase ha una dinamica, produce profili calcolabili e conduce a predizioni confutabili.

Tre nozioni devono restare distinte. Una massa negativa reale ha $m<0$ e $m^2>0$; nel settore Janus è associata a energia negativa e a una propria metrica. Una massa immaginaria, $m=i\mu$, ha $m^2<0$ e descrive formalmente un tachione nella relatività speciale; questo documento non rivendica l'esistenza di tachioni materiali. L'antimateria non è identificata con il settore negativo: l'esperimento ALPHA-g ha osservato l'antiidrogeno cadere verso il basso, nello stesso senso della materia ordinaria [6].

Nel modello efficace seguente, $e^{i\theta}$ non denota una massa complessa osservabile. È un fattore di orientamento per il settore, per la sua sorgente gravitazionale vista dal nostro settore e per la sua condizione al contorno temporale.

## 2. Ipotesi

**H1. Campo di fase.** Esiste un campo scalare di orientamento $\theta(x,t)$, definito modulo $2\pi$, i cui valori stabili preferiti sono $\theta=0$ e $\theta=\pi$.

**H2. Settori.** Il valore $\theta=0$ descrive il nostro settore. Il valore $\theta=\pi$ descrive il settore gemello Janus. I valori intermedi descrivono regioni di transizione, non necessariamente nuove particelle.

**H3. Lacuna gravitazionale.** Una galassia corrisponde a una regione in cui $\theta$ sale gradualmente da $0$ al centro a $\pi$ nell'ambiente. Rispetto al fondo negativo, questa lacuna produce una perturbazione gravitazionale positiva.

**H4. Mescolamento temporale.** La fase controlla anche i pesi relativi delle risposte ritardate e anticipate. Il settore positivo è dominato dalla risposta ritardata, il settore negativo dalla risposta anticipata nelle nostre coordinate, e il confine $\theta=\pi/2$ è temporalmente simmetrico.

**H5. Nessuna segnalazione.** La componente anticipata rappresenta una condizione al contorno e correlazioni simmetriche nel tempo. Non deve consentire alcun messaggio controllabile verso il passato. Qualsiasi completamento relativistico del modello dovrà dimostrare questa proprietà.

## 3. Formalismo efficace newtoniano

### 3.1. La fase come angolo di deplezione

La definizione più coerente non è una densità con segno proporzionale a $\cos\theta$, ma una frazione di deplezione del bagno negativo:

$$f_-(\theta)=\frac{1-\cos\theta}{2}=\sin^2\left(\frac{\theta}{2}\right). \tag{2}$$

La densità negativa presente localmente, in valore assoluto, è

$$|\rho_-(r)|=\rho_c f_-(\theta(r)), \tag{3}$$

dove $\rho_c$ è la densità del bagno lontano dalla galassia. La perturbazione positiva rispetto al fondo è quindi

$$\delta\rho_\theta=\rho_c\left[1-f_-(\theta)\right]=\rho_c\frac{1+\cos\theta}{2}. \tag{4}$$

Così $\theta=0$ significa una lacuna vuota di massa negativa, $\theta=\pi/2$ un bagno presente per metà, e $\theta=\pi$ il bagno completo. Nell'approssimazione newtoniana, dopo la sottrazione del fondo cosmologico, il potenziale efficace $\Phi$ obbedisce a

$$\nabla^2\Phi=4\pi G\left[\rho_b+\delta\rho_\theta\right], \tag{5}$$

dove $\rho_b$ è la densità barionica ordinaria. L'equazione (5) è una legge efficace locale. Non sostituisce ancora le equazioni bimetriche relativistiche del modello Janus.

### 3.2. Profilo radiale di una lacuna

Per una galassia sferica idealizzata, adotto

$$\theta(r)=2\arctan\left(\frac{r}{R_\theta}\right), \tag{6}$$

dove $R_\theta$ è il raggio di transizione. Questo profilo soddisfa $\theta(0)=0$, $\theta(R_\theta)=\pi/2$, e $\theta(r)\to\pi$ per $r\to\infty$. Sostituendo (6) in (4), la densità efficace di fase diventa

$$\delta\rho_\theta(r)=\frac{\rho_c}{1+(r/R_\theta)^2}. \tag{7}$$

La massa efficace di fase all'interno del raggio $r$, con $x=r/R_\theta$, è

$$M_\theta(<r)=4\pi\rho_c R_\theta^3\left[x-\arctan x\right], \tag{8}$$

e la corrispondente velocità circolare è

$$v_\theta^2(r)=\frac{GM_\theta(<r)}{r}=v_\infty^2\left[1-\frac{\arctan x}{x}\right], \tag{9}$$

con

$$v_\infty^2=4\pi G\rho_c R_\theta^2. \tag{10}$$

Al raggio immaginario $r=R_\theta$, $v_\theta/v_\infty=\sqrt{1-\pi/4}\simeq0.463$. La velocità totale del modello è $v_{\mathrm{tot}}^2=v_b^2+v_\theta^2$.

L'equazione (7) deve essere enunciata chiaramente: è matematicamente identica a un alone con nucleo pseudoisotermico. Le curve di rotazione da sole non distingueranno quindi mai l'interpretazione di fase da quell'alone. Ciò che può distinguerla è la legge di scala di $\rho_c$ e $R_\theta$, la dipendenza dall'ambiente ed eventualmente l'accoppiamento con il lensing.

![Modello giocattolo](figures/janus_complexe_rotation.png)

**Figura 1.** Modello giocattolo con $R_\theta=8$ kpc e $v_\infty=170$ km/s. A sinistra: soli barioni, sola componente di fase e totale. A destra: profilo di fase $\theta(r)$ e densità efficace normalizzata.

### 3.3. Verifica dinamica: un doppio pozzo scalare non basta

Una lagrangiana schematica per $\theta$ sarebbe

$$\mathcal{L}_\theta=-\frac{f_\theta^2}{2}(\partial\theta)^2-V_0\sin^2\theta+\mathcal{L}_{\mathrm{coupling}}. \tag{11}$$

Il potenziale $V_0\sin^2\theta$ ha due minimi, a $0$ e $\pi$, e una barriera massima a $\pi/2$. Tuttavia, per il profilo radiale adottato,

$$\nabla^2\theta=\frac{\sin\theta(1+\cos\theta)}{r^2}. \tag{12}$$

Con un campo scalare ordinario e un potenziale a doppio pozzo $U(\theta)=V_0\sin^2\theta$, l'equazione statica sarebbe

$$f_\theta^2\nabla^2\theta-2V_0\sin\theta\cos\theta=0. \tag{13}$$

Per $\theta>\pi/2$, entrambi i termini a sinistra sono positivi: l'equazione non può essere soddisfatta. Inoltre, l'energia di coda del potenziale, proporzionale a $\int x^2\sin^2\theta\,dx$ con $x=r/R_\theta$, cresce approssimativamente come $4x$ a grande cutoff e quindi diverge senza troncamento. Anche la massa efficace racchiusa cresce come $M_\theta(<r)\propto r$ a grande raggio, richiedendo un raccordo cosmologico o un troncamento da parte di lacune vicine.

Conclusione della verifica: $\theta$ deve per ora essere trattato come un parametro d'ordine efficace che descrive la deplezione del settore negativo, non come un campo scalare fondamentale già derivato da un doppio pozzo. La sua dinamica dovrà provenire o da un'azione più ricca o dall'equilibrio a due fluidi del modello Janus. Il profilo (6) è un ansatz da derivare, non ancora una soluzione dimostrata.

## 4. Fase e retrocausalità

Definisco i pesi ritardato e anticipato mediante

$$w_{\mathrm{ret}}(\theta)=\frac{1+\cos\theta}{2}, \qquad w_{\mathrm{adv}}(\theta)=\frac{1-\cos\theta}{2}. \tag{14}$$

Si noti che $w_{\mathrm{adv}}=f_-$ e $w_{\mathrm{ret}}=1-f_-$: i pesi temporali sono la frazione di deplezione stessa. La funzione di Green efficace schematica è

$$G_\theta=w_{\mathrm{ret}}(\theta)G_{\mathrm{ret}}+w_{\mathrm{adv}}(\theta)G_{\mathrm{adv}}. \tag{15}$$

| Fase | Peso ritardato | Peso anticipato | Interpretazione |
| --- | ---: | ---: | --- |
| $\theta=0$ | 1 | 0 | Freccia locale ordinaria |
| $\theta=\pi/2$ | 1/2 | 1/2 | Simmetria temporale massima |
| $\theta=\pi$ | 0 | 1 | Freccia invertita nelle nostre coordinate |

Il caso $\theta=\pi/2$ richiama formalmente la teoria dell'assorbitore di Wheeler-Feynman, basata su una combinazione metà ritardata e metà anticipata [3]. Nella presente ipotesi, questa simmetria non è universale: è localizzata sui confini di fase. La lettura proposta dell'equazione (1) è allora: $\cos\theta$ dà il segno del settore e l'orientamento dominante della freccia locale; $\sin\theta$ misura il mescolamento tra risposte ritardate e anticipate; il mescolamento è massimo quando la fase è immaginaria, a $\theta=\pi/2$.

Il settore $\theta=\pi$ non deve essere inteso come un luogo in cui il tempo sarebbe anormale per i suoi stessi abitanti. L'inversione è relativa alle nostre coordinate e alla nostra condizione al contorno. Una formulazione covariante dovrà specificare come le due frecce locali si raccordano senza violazione osservabile della causalità. Nessun risultato in questo documento testa la componente retrocausale; il test SPARC seguente riguarda solo il profilo gravitazionale e la sua legge di scala.

## 5. Predizioni e criteri di falsificazione

### P1. Legge di scala del raggio di transizione

Se $\rho_c$ è universale, l'equazione (10) dà $v_\infty\propto R_\theta$. La relazione barionica di Tully-Fisher dà approssimativamente $M_b\propto v_{\mathrm{flat}}^4$ [5]. Se $v_\infty$ segue la velocità piatta osservata, il modello predice

$$R_\theta\propto M_b^{1/4}. \tag{16}$$

Tre ipotesi di scala devono essere distinte prima dell'adattamento: raggio universale, pendenza $0$ in $\log R_\theta$ rispetto a $\log M_b$; densità di fase universale, pendenza $1/4$; accelerazione universale $v_\infty^2/R_\theta$, pendenza $1/2$.

### P2. Forma di transizione universale

La funzione $v_\theta(r)/v_\infty$ dipende solo da $x=r/R_\theta$. Le curve adattate devono rispettare questa forma senza un parametro di forma supplementare per galassia. Poiché la forma è quella di un alone pseudoisotermico, il concorrente rilevante non è solo il profilo NFW con cuspide [8], ma anche profili con nucleo come Burkert [7].

### P3. Dinamica e lensing gravitazionale

Il modello dovrà specificare, prima dell'adattamento, come i fotoni si accoppiano al gradiente di $\theta$. Predirà allora una relazione precisa tra la massa dinamica inferita da stelle e gas e la massa inferita dal lensing gravitazionale. Se questa relazione è identica a quella di un alone ordinario in ogni osservabile, la fase sarà solo una ridescrizione dell'alone.

### P4. Effetto ambientale

Se il confine di fase è imposto dall'ambiente negativo, i parametri $R_\theta$ e $\rho_c$ possono dipendere dall'isolamento della galassia, dalla posizione nell'ammasso o dalla vicinanza a un vuoto cosmico. Questa dipendenza dovrà essere predetta quantitativamente prima di essere cercata nei dati.

### Criteri di abbandono

La presente versione deve essere abbandonata o profondamente rivista se gli adattamenti SPARC sono sistematicamente peggiori di quelli di un alone standard a parità di numero di parametri; se la legge di scala (16) è esclusa dai dati; se $\rho_c$ deve variare di ordini di grandezza senza un meccanismo esplicativo; se nessun completamento relativistico stabile evita il moto runaway e la segnalazione verso il passato; o se il lensing gravitazionale contraddice l'accoppiamento ai fotoni eventualmente adottato. I problemi di runaway delle masse negative sono classici e devono essere affrontati esplicitamente [2,4].

## 6. Test SPARC: metodi

### 6.1. Dati e campione

Utilizzo il database SPARC di modelli di massa di galassie a disco con fotometria Spitzer e curve di rotazione accurate [5]. La tabella pubblica dei modelli di massa fornisce, per ciascun raggio, la velocità osservata e la sua incertezza e i contributi di velocità di gas, disco e bulge tabulati per un rapporto massa-luminosità pari a uno. La tabella del campione fornisce distanza, inclinazione, luminosità a 3.6 micron, raggio efficace e brillanza superficiale, lunghezza di scala del disco e brillanza superficiale centrale, massa HI, velocità piatta e un indicatore di qualità, con 1 che denota alta qualità.

Il test si è svolto in tre fasi: un pilota su 12 galassie che coprono un ampio intervallo di massa; un test di robustezza sulle stesse galassie con tutti i punti; e un'espansione a 40 galassie di qualità 1. Il campione di espansione consiste nelle 10 galassie pilota di qualità 1 più 30 aggiunte di qualità 1 con inclinazione di almeno 40 gradi, distribuite per strati di velocità piatta da 46 a 314 km/s, per 941 punti di curva di rotazione in totale. Due galassie pilota di qualità 2, DDO154 e UGCA444, sono escluse dal campione di espansione. La massa barionica è stimata come $M_b=0.5L_{[3.6]}+1.33M_{\mathrm{HI}}$, in unità di $10^9\,M_\odot$.

I file CSV estratti per singola galassia sono inclusi nel repository di accompagnamento. Sono stati trascritti dalle tabelle SPARC pubbliche per questa analisi e dovrebbero essere verificati rispetto alle tabelle originali prima di qualsiasi sottomissione a una rivista.

### 6.2. Modelli

Per ciascuna galassia, il modello adattato è

$$v_{\mathrm{mod}}^2(r)=V_{\mathrm{gas}}|V_{\mathrm{gas}}|+\Upsilon_{\mathrm{disk}}V_{\mathrm{disk}}^2+\Upsilon_{\mathrm{bul}}V_{\mathrm{bul}}^2+v_{\mathrm{halo}}^2(r), \tag{17}$$

con $\Upsilon_{\mathrm{bul}}=1.4\,\Upsilon_{\mathrm{disk}}$. Vengono confrontate tre componenti di alone a due parametri. Fase: equazione (9), parametri $R_\theta$ e $v_\infty$. NFW: parametri $V_{200}$ e concentrazione $c$, con $R_{200}=V_{200}/0.73$. Burkert: densità $\rho_0/[(1+r/r_0)(1+(r/r_0)^2)]$, parametri $r_0$ e una scala di velocità $v_B$ definita da $v_B^2=2\pi G\rho_0r_0^2$, che dà $v^2=v_B^2[\ln(1+x)+\tfrac12\ln(1+x^2)-\arctan x]/x$ con $x=r/r_0$.

I limiti dei parametri sono $R_\theta\in[0.03,80]$ kpc, $v_\infty\in[5,600]$ km/s, $V_{200}\in[10,600]$ km/s, $c\in[1,60]$, $r_0\in[0.05,100]$ kpc, e $v_B\in[5,900]$ km/s. Gli adattamenti utilizzano minimi quadrati limitati con partenze multiple nei logaritmi dei parametri.

### 6.3. Varianti

Sei varianti testano la robustezza. Riferimento: $\Upsilon_{\mathrm{disk}}$ libero con un prior log-normale centrato su 0.5 con larghezza 0.15 dex, tutti i punti, incertezze tabulate. $\Upsilon$ fisso: $\Upsilon_{\mathrm{disk}}=0.5$. $\Upsilon$ libero: nessun prior, limitato a $[0.05,1.5]$. Nessun chiloparsec interno: punti con $r<1$ kpc esclusi. Nessuno dei primi tre punti: i tre punti più interni esclusi. Soglia del cinque per cento: incertezze sostituite da $\sqrt{e_V^2+(0.05V_{\mathrm{obs}})^2}$, tenendo conto di sistematiche come l'inclinazione che non sono incluse negli errori tabulati.

Le quantità decisive, specificate nella nota di lavoro prima dell'adattamento, sono la qualità dell'adattamento a parità di numero di parametri, la pendenza di $\log R_\theta$ rispetto a $\log M_b$, e la dispersione di $\rho_c$ derivata dall'equazione (10). Il protocollo è stato specificato in una nota di lavoro prima degli adattamenti, ma non è stato preregistrato esternamente con un timestamp; il presente deposito intende fissare lo stato dell'ipotesi prima del test holdout proposto di seguito.

## 7. Risultati

### 7.1. Pilota e robustezza

Nel pilota su 12 galassie, gli adattamenti di fase erano competitivi con NFW a parità di numero di parametri, con una pendenza di $\log R_\theta$ rispetto a $\log M_b$ di $0.18\pm0.07$ dopo la correzione di un errore di scala jackknife nei rapporti interni, e una dispersione di $\rho_c$ di circa 0.55 dex. Il test di robustezza, utilizzando tutti i 364 punti delle galassie pilota e aggiungendo il concorrente Burkert, ha mostrato che il vantaggio su NFW era in gran parte un effetto di nucleo: Burkert era il migliore in 7 galassie su 12, la fase in 3 e NFW in 2, mentre la fase batteva NFW in 9 su 12 e Burkert in 5 su 12. Ciò ha motivato l'espansione.

### 7.2. Espansione a 40 galassie: qualità dell'adattamento

| Variante | Migliore dei tre (fase/NFW/Burkert) | La fase batte NFW | La fase batte Burkert | $\chi^2$ fase | $\chi^2$ Burkert | $\chi^2$ NFW |
| --- | --- | --- | --- | --- | --- | --- |
| Riferimento | 13/5/22 | 29/40 | 18/40 | 2421 | 2337 | 3121 |
| $\Upsilon$ fisso | 16/3/21 | 34/40 | 19/40 | 4499 | 5508 | 6479 |
| $\Upsilon$ libero | 13/6/21 | 29/40 | 17/40 | 2405 | 2272 | 3053 |
| Nessun $r<1$ kpc | 13/8/19 | 27/40 | 20/40 | 2017 | 1986 | 2365 |
| Nessuno dei primi tre punti | 14/8/18 | 25/40 | 21/40 | 1788 | 1711 | 1738 |
| Soglia 5% | 14/3/23 | 31/40 | 16/40 | 455 | 381 | 1026 |

I totali di chi-quadrato sono confrontabili solo all'interno di una variante, poiché tagli e incertezze cambiano tra varianti. Nella variante di riferimento, il chi-quadrato ridotto mediano è 0.82 per la fase, 0.77 per Burkert e 1.65 per NFW. Il $\Delta\chi^2$ mediano di fase meno Burkert è $+0.4$: quasi uguaglianza per la galassia tipica, con Burkert avanti in totale di 84.

Contro NFW, la fase vince in 29 galassie su 40 nella variante di riferimento. La qualificazione importante è che, dopo aver rimosso i tre punti più interni, la fase vince ancora in 25 galassie su 40 con un $\Delta\chi^2$ mediano di $-0.4$, ma il totale si inverte a $+50$ a favore di NFW. Il vantaggio totale su NFW è quindi concentrato nelle regioni interne, esattamente dove un nucleo batte una cuspide. Battere NFW non è una prova specifica a favore dell'interpretazione di fase.

![Differenze di chi-quadrato](figures/expansion_sparc_dchi2.png)

**Figura 2.** $\Delta\chi^2$ per galassia nella variante di riferimento, troncato a $\pm80$. I valori negativi favoriscono la fase. Rosso: fase meno NFW. Verde: fase meno Burkert.

### 7.3. Densità di transizione: versione universale respinta

Sei galassie danno $R_\theta$ al di sotto del primo raggio misurato. Per due di esse, NGC5371 e NGC5907, $R_\theta$ collassa verso zero e $\rho_c$ diventa formalmente enorme, 553 e 33 $M_\odot\,\mathrm{pc}^{-3}$, senza significato fisico: il nucleo è irrisolto ed esiste solo un limite. Escludere i sei casi irrisolti lascia 34 galassie.

Per queste 34 galassie risolte, la dispersione di $\rho_c$ è **0.536 dex**, con mediana $0.048\,M_\odot\,\mathrm{pc}^{-3}$. Questo è il valore del pilota, invariato dal campione più grande. Sottrarre le incertezze di profilo in quadratura lascia una dispersione intrinseca di circa 0.40 dex. Né il trattamento di $\Upsilon$, né la stabilità di $R_\theta$ tra varianti, né la qualità dell'adattamento la restringono materialmente: 0.49 dex a $\Upsilon$ fisso, 0.52 dex per buoni adattamenti, 0.49 dex per galassie a bassa brillanza superficiale. Secondo il criterio fissato in anticipo, la versione a densità universale è respinta nella sua forma grezza. Per confronto, la densità centrale di Burkert $\rho_0$ ha una dispersione di 0.57 dex sullo stesso campione; la non universalità della densità centrale è qui generica ai profili con nucleo, ma Burkert non predice l'universalità, mentre il modello di fase nella sua forma grezza la predice.

### 7.4. Relazioni di scala

Sulle 34 galassie risolte, la pendenza di $\log R_\theta$ rispetto a $\log M_b$ è $0.12\pm0.06$ nella variante di riferimento. Una pendenza di $1/2$ è fermamente esclusa; $1/4$ si trova 2.3 sigma sopra la stima e $0$ si trova 2.2 sigma sotto. La pendenza dipende dal trattamento di $\Upsilon$: a $\Upsilon$ fisso è $0.25\pm0.06$, esattamente la predizione a densità universale. La legge di scala è quindi fragile.

Il risultato sorprendente è la regressione multipla

$$\log R_\theta = 0.25\log M_b - 0.18\log\mathrm{SBeff} + \mathrm{constant}, \tag{18}$$

con errori sui coefficienti di 0.09 e 0.10. A brillanza superficiale fissa, l'esponente $1/4$ è recuperato. Coerentemente, $\rho_c$ correla con la brillanza superficiale efficace: pendenza $0.34\pm0.12$ in $\log\rho_c$ rispetto a $\log\mathrm{SBeff}$, Pearson $r=0.46$, $p=0.007$, sulle galassie risolte. La correlazione sopravvive aggiungendo $V_{\mathrm{flat}}$ alla regressione, mentre $V_{\mathrm{flat}}$ no. C'è anche un'anticorrelazione con la frazione di gas. La dispersione residua intorno alla relazione con la brillanza superficiale è 0.48 dex, ancora grande: la brillanza superficiale spiega parte della variazione, non la maggior parte.

Due invarianti secondari meritano di essere registrati. Il rapporto $v_\infty/V_{\mathrm{flat}}$ ha mediana 1.015 con dispersione 0.06 dex. L'accelerazione $v_\infty^2/R_\theta$ ha mediana $2.2\times10^{-10}$ m/s² con dispersione 0.36 dex, meno dispersa di $\rho_c$ ma correlata con la brillanza superficiale.

![Relazioni di scala](figures/expansion_sparc_echelle.png)

**Figura 3.** A sinistra: raggio di transizione rispetto alla massa barionica per le 34 galassie risolte, con linee di riferimento di pendenza 0, 1/4 e 1/2. A destra: densità di transizione rispetto alla brillanza superficiale efficace, con pendenza adattata 0.34.

## 8. Discussione

### 8.1. Che cosa stabilisce il test

Tre conclusioni sono solide all'interno del protocollo dichiarato. Primo, una componente con nucleo è fortemente preferita rispetto a NFW nella maggior parte di queste galassie, e il profilo di fase condivide quella preferenza perché è un profilo con nucleo. Secondo, Burkert è almeno altrettanto buono della fase nel complesso e migliore per la galassia tipica; la forma di fase non ha alcun vantaggio dimostrato rispetto a un alone standard con nucleo. Terzo, la predizione grezza a densità universale fallisce: $\rho_c$ varia intrinsecamente di circa mezzo dex, nel pilota come nell'espansione.

### 8.2. Ipotesi rivista: compressione da parte della densità superficiale barionica

La dipendenza dalla brillanza superficiale motiva un'ipotesi rivista: la lacuna di fase è compressa dalla densità superficiale barionica, così che una galassia compatta e brillante scava una lacuna più densa e più piccola. Quantitativamente,

$$\rho_c \approx 0.057\left(\frac{\mathrm{SBeff}}{100\,L_\odot\,\mathrm{pc}^{-2}}\right)^{1/3} M_\odot\,\mathrm{pc}^{-3}. \tag{19}$$

Combinata con $v_\infty\propto M_b^{1/4}$ e l'equazione (10), questa predice

$$R_\theta\propto M_b^{1/4}\,\mathrm{SBeff}^{-1/6}, \tag{20}$$

coerente con la regressione multipla (18). L'esponente $1/3$ è post hoc. Deve essere preregistrato e testato sulle restanti galassie SPARC di qualità 1 non utilizzate qui. Se la pendenza di $\rho_c$ rispetto a SBeff lì è compatibile con $1/3$ e la dispersione residua resta al di sotto di circa 0.5 dex, la versione rivista sopravvive. In caso contrario, $\rho_c$ varia senza una legge semplice e la fase diventa un alone pseudoisotermico rinominato.

Manca una derivazione fisica dell'esponente. Le vie candidate includono l'equilibrio di pressione tra il bagno negativo e il disco barionico, un equilibrio di deplezione in cui la densità del bagno risponde al potenziale barionico locale, e una dipendenza ambientale che si maschera da dipendenza dalla brillanza superficiale. Queste sono distinguibili in linea di principio: l'equilibrio di pressione predice una relazione con la densità nel piano mediano del disco piuttosto che con la sola brillanza superficiale di luminosità, mentre un'origine ambientale predice residui correlati con l'isolamento a brillanza superficiale fissa.

### 8.3. Limitazioni

Il campione è stratificato per velocità piatta, non casuale, e include le galassie pilota. I punti delle curve di rotazione sono stati trascritti da tabelle pubbliche e devono essere verificati. Gli adattamenti assumono simmetria sferica per la componente di fase, rapporto massa-luminosità bulge-disco fisso e nessun adattamento di distanza o inclinazione. Diverse galassie sono adattate male da ogni modello, in particolare ESO563-G021, NGC2403, IC4202, NGC5055 e NGC5033, e i totali sono sensibili a esse. La componente retrocausale è non testata. Il completamento relativistico, l'accoppiamento ai fotoni, la stabilità runaway e la derivazione del profilo restano aperti. La legge di scala rivista è post hoc e la sua dispersione residua è grande.

## 9. Conclusione

Estendere l'alternativa Janus in una fase continua dà un quadro efficace coerente: una galassia come lacuna di deplezione in un bagno negativo, un confine immaginario a $\theta=\pi/2$ dove i pesi ritardato e anticipato sono uguali, e una componente di curva di rotazione calcolabile. Il test SPARC mostra che questa componente si comporta come un buon alone con nucleo, non migliore di Burkert, e che la sua densità caratteristica non è universale. La pista empirica sopravvissuta è una legge di scala di compressione, $\rho_c\propto\mathrm{SBeff}^{1/3}$, che ripristina la legge del raggio di transizione $M_b^{1/4}$ a brillanza superficiale fissa. Il valore dell'ipotesi dipende ora da tre compiti: derivare il profilo di fase invece di postularlo, costruire un completamento relativistico causale e validare la legge di scala rivista su un campione indipendente e preregistrato.

## Disponibilità di dati e codice

Il repository di accompagnamento contiene i file CSV estratti delle curve di rotazione SPARC utilizzati qui, le tabelle dei risultati del pilota, della robustezza e dell'espansione, le figure, la precedente nota di lavoro versione 0.2 e il codice Python per l'analisi di espansione e la simulazione giocattolo. I dati SPARC restano proprietà dei loro autori originali e dovrebbero essere citati come nel riferimento [5].

## Ringraziamenti e dichiarazione

L'implementazione computazionale, l'assistenza nell'estrazione dei dati e la preparazione del manoscritto sono state assistite da un sistema di IA in dialogo con l'autore. L'ipotesi, la decisione di testarla rispetto a Burkert oltre che a NFW, e la responsabilità scientifica delle affermazioni restano dell'autore. Gli errori sono dell'autore.

## Riferimenti

[1] J.-P. Petit, Cosmological bimetric model with interacting positive and negative masses and two different speeds of light, in agreement with the observed acceleration of the Universe, *Modern Physics Letters A* 29, 1450182 (2014).

[2] H. Bondi, Negative mass in general relativity, *Reviews of Modern Physics* 29, 423-428 (1957).

[3] J. A. Wheeler e R. P. Feynman, Interaction with the absorber as the mechanism of radiation, *Reviews of Modern Physics* 17, 157-181 (1945).

[4] J. S. Farnes, A unifying theory of dark energy and dark matter: Negative masses and matter creation within a modified $\Lambda$CDM framework, *Astronomy and Astrophysics* 620, A92 (2018).

[5] F. Lelli, S. S. McGaugh e J. M. Schombert, SPARC: Mass models for 175 disk galaxies with Spitzer photometry and accurate rotation curves, *Astronomical Journal* 152, 157 (2016); F. Lelli et al., One law to rule them all: The radial acceleration relation of galaxies, *Astrophysical Journal* 836, 152 (2017).

[6] ALPHA Collaboration, Observation of the effect of gravity on the motion of antimatter, *Nature* 621, 716-722 (2023).

[7] A. Burkert, The structure of dark matter halos in dwarf galaxies, *Astrophysical Journal Letters* 447, L25-L28 (1995).

[8] J. F. Navarro, C. S. Frenk e S. D. M. White, The structure of cold dark matter halos, *Astrophysical Journal* 462, 563-575 (1996).
