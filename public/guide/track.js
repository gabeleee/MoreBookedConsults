// Analytics for the static buyer's guide pages (same GA4 property + PostHog project as the Next.js pages).
(function(){
  var GA='G-FS79BPHH7X';
  var off=false;
  try{var q=new URLSearchParams(location.search).get('notrack');if(q==='1')localStorage.setItem('notrack','1');if(q==='0')localStorage.removeItem('notrack');off=localStorage.getItem('notrack')==='1';}catch(e){}
  window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments);};
  if(off){window['ga-disable-'+GA]=true;}
  gtag('js',new Date());gtag('config',GA);
  var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+GA;document.head.appendChild(s);
  if(off)return;
  !function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister identify alias set_config reset opt_in_capturing opt_out_capturing has_opted_out_capturing get_distinct_id".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
  posthog.init('phc_yDq8ATrKZD7qEy4KEJ3KnJSfEa6pH2wRw5n4iAC8jvtH',{api_host:'https://us.i.posthog.com',person_profiles:'identified_only'});
  posthog.register({site:'mbc',section:'guide'});
})();
