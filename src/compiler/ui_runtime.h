typedef struct {float x,y;} UiPoint;
typedef struct {UiPoint origin;float width,height;} UiRect;
static void* ui_sel(void**api,const char*name){return ((void*(*)(const char*))api[5])(name);}
static void* ui_msg(void**api,void*object,const char*name){return ((void*(*)(void*,void*))api[4])(object,ui_sel(api,name));}
__attribute__((visibility("default"))) u32 rt_ui_active(void**api,u32*ui){
 void*app=((void*(*)(const char*))api[6])("UIApplication");app=ui_msg(api,app,"sharedApplication");
 return (u32)ui_msg(api,app,"applicationState")==0&&ui[7]&&ui_msg(api,(void*)ui[7],"window")!=0;
}
__attribute__((visibility("default"))) u32 rt_gesture(void**api,u32*ui,void*recognizer){
 if(ui[29]||!rt_ui_active(api,ui)){ui[14]=0;return 0;}
 u32 state=(u32)ui_msg(api,recognizer,"state");void*view=(void*)ui[7];UiRect rect;UiPoint point,delta;
 ((void(*)(UiRect*,void*,void*))api[21])(&rect,view,ui_sel(api,"bounds"));
 ((void(*)(UiPoint*,void*,void*,void*))api[21])(&point,recognizer,ui_sel(api,"locationInView:"),view);
 ((void(*)(UiPoint*,void*,void*,void*))api[21])(&delta,recognizer,ui_sel(api,"translationInView:"),view);
 float width=rect.width,height=rect.height,center=width*.5f;
 if(!(width>100&&height>100)){ui[14]=0;return 0;}
 if(state==1){float x=point.x-delta.x,y=point.y-delta.y;ui[14]=(x>=center-width*.08f&&x<=center+width*.08f&&y>=-2&&y<=32);*(float*)&ui[15]=point.y;ui[19]++;}
 if(state==1||state==2||state==3){
  if(point.x<center-width*.10f||point.x>center+width*.10f||point.y+12<*(float*)&ui[15])ui[14]=0;
  *(float*)&ui[15]=point.y;
 }
 if(state==3){u32 accept=ui[14]&&point.y>=height-32&&delta.y>=height-64;ui[14]=0;if(accept)ui[17]++;else ui[16]++;return accept;}
 if(state>=4)ui[14]=0;
 return 0;
}
static void import_scan_root(Context*c,const char*root){
 void*d=((void*(*)(const char*))c->api[16])(root);if(!d)return;
 while(c->import_count<24){u8*de=((u8*(*)(void*))c->api[17])(d);if(!de)break;char*n=dir_name(de);if(!n||(!suffix(n,".csa")&&!suffix(n,".csi")))continue;
  ImportFile*f=&c->import_file[c->import_count++];text(f->name,n,128);text(f->path,root,384);u32 at=length(f->path,384);text(f->path+at,n,384-at);
 }
 ((int(*)(void*))c->api[18])(d);
}
static int import_copy(Context*c,const char*source,const char*dest,u32 maximum){
 void*f=openfile(c,source);if(!f)return -1;u8*data=alloc(c,maximum+1);if(!data){closefile(c,f);return -2;}
 u32 size=fread_(c,data,maximum+1,f);closefile(c,f);if(size>maximum){release(c,data);return -3;}
 f=((void*(*)(const char*,const char*))c->api[1])(dest,"wb");if(!f){release(c,data);return -4;}
 u32 result=((u32(*)(const void*,u32,u32,void*))c->api[13])(data,1,size,f);closefile(c,f);release(c,data);return result==size?0:-5;
}
static void import_tick(Context*c){
 if(c->import_refresh){c->import_busy=1;c->import_refresh=0;c->import_count=0;
  import_scan_root(c,ROOT);import_scan_root(c,"/var/mobile/Documents/Downloads/");import_scan_root(c,"/var/mobile/Media/Downloads/");import_scan_root(c,"/var/mobile/Documents/");
  text(c->import_message,c->import_count?"Выберите файл. Поиск: CS, Documents и Downloads.":"Файлов нет. Положите .csi/.csa в Documents/CS или Downloads.",192);c->import_busy=0;c->import_epoch++;
 }
 if(c->import_pending){u32 i=c->import_pending-1;c->import_pending=0;if(i>=c->import_count)return;
  ImportFile*f=&c->import_file[i];char dest[384];path(dest,f->name);
  if(equal(f->path,dest)){text(c->import_message,"Уже добавлен в CS. Откройте главное меню CLEO.",192);c->refresh=1;}
  else{void*exists=openfile(c,dest);if(exists){closefile(c,exists);text(c->import_message,"Такой файл уже есть в CS. Переименуйте новый файл.",192);}
   else{int result=import_copy(c,f->path,dest,MAXCODE);if(result){text(c->import_message,"Ошибка копирования: доступ к файлу или размер >64 КиБ.",192);}
    else{char source_fxt[384],dest_fxt[384];text(source_fxt,f->path,384);text(dest_fxt,dest,384);u32 a=length(source_fxt,384),b=length(dest_fxt,384);text(source_fxt+a-4,".fxt",5);text(dest_fxt+b-4,".fxt",5);import_copy(c,source_fxt,dest_fxt,16384);text(c->import_message,"Добавлено: ",192);text(c->import_message+length(c->import_message,192),f->name,170);c->refresh=1;}
   }
  }c->import_epoch++;
 }
}
__attribute__((visibility("default"))) void rt_import_prepare(Context*c){if(c)c->import_refresh=1;}
__attribute__((visibility("default"))) u32 rt_import_count(Context*c){return c&&!c->import_busy?c->import_count:0;}
__attribute__((visibility("default"))) const char* rt_import_title(Context*c,u32 i){return c&&i<c->import_count?c->import_file[i].name:"";}
__attribute__((visibility("default"))) const char* rt_import_message(Context*c){return !c?"Сначала загрузите сохранение в GTA SA.":c->import_refresh||c->import_busy?"Чтение папок со скриптами...":c->import_message;}
__attribute__((visibility("default"))) u32 rt_import_epoch(Context*c){return c?c->import_epoch:0;}
__attribute__((visibility("default"))) void rt_import_queue(Context*c,u32 i){if(c&&i<c->import_count)c->import_pending=i+1;}

/* Poll only unknown files; retain every live VM and entry index. Two identical
   content snapshots are required before accepting a USB transfer. */
static void autodiscover(Context*c,u32 clock){
 if(c->auto_next&&(i32)(clock-c->auto_next)<0)return;c->auto_next=clock+2000;c->auto_scans++;
 if(c->count>=FILES)return;
 void*d=((void*(*)(const char*))c->api[16])(ROOT);if(!d)return;
 u32 hash=2166136261u;char names[FILES][128];u32 count=0;
 while(count<FILES){u8*de=((u8*(*)(void*))c->api[17])(d);if(!de)break;char*n=dir_name(de);if(!n||(!suffix(n,".csa")&&!suffix(n,".csi")))continue;
  int known=0;for(u32 i=0;i<c->count;i++)if(equal(n,c->file[i].file)){known=1;break;}if(known)continue;
  char p[384];path(p,n);void*f=openfile(c,p);if(!f)continue;u8*bytes=alloc(c,MAXCODE+1);if(!bytes){closefile(c,f);break;}u32 size=fread_(c,bytes,MAXCODE+1,f);closefile(c,f);
  int adapter=size==sizeof(known_adapter);for(u32 i=0;adapter&&i<size;i++)if(bytes[i]!=known_adapter[i])adapter=0;
  if(!adapter&&size&&size<=MAXCODE){text(names[count++],n,128);for(u32 i=0;n[i];i++)hash=(hash^(u8)n[i])*16777619u;for(u32 i=0;i<size;i++)hash=(hash^bytes[i])*16777619u;}
  release(c,bytes);
 }
 ((int(*)(void*))c->api[18])(d);
 if(!count){c->auto_seen=0;return;}if(!c->auto_seen||hash!=c->auto_hash){c->auto_hash=hash;c->auto_seen=1;return;}
 c->auto_seen=0;c->busy=1;
 for(u32 i=0;i<count&&c->count<FILES;i++){
  Entry*e=&c->file[c->count];zero(e,sizeof(*e));text(e->file,names[i],128);text(e->title,names[i],128);e->kind=suffix(names[i],".csa");char p[384];path(p,names[i]);void*f=openfile(c,p);if(!f)continue;
  e->code=alloc(c,MAXCODE+1);if(!e->code){closefile(c,f);continue;}e->size=fread_(c,e->code,MAXCODE+1,f);closefile(c,f);
  if(!e->size||e->size>MAXCODE){release(c,e->code);zero(e,sizeof(*e));continue;}
  find_title(c,e);if(validate(c,e))fxt_load(c,e);u32 index=c->count++;c->auto_added++;if(e->kind&&e->status==0)start(c,index);
 }
 c->busy=0;c->epoch++;
}

typedef struct {float a,b,c,d,tx,ty;} UiTransform;
/* Keep UIKit layout changes out of the game's CAEAGLLayer-backed view. */
__attribute__((visibility("default"))) u32 rt_attach_panel(void**api,u32*ui,void*panel){
 void*view=(void*)ui[7];void*parent=ui_msg(api,view,"superview");if(!parent)return 0;
 UiRect bounds;UiPoint center;UiTransform transform;
 ((void(*)(UiRect*,void*,void*))api[21])(&bounds,view,ui_sel(api,"bounds"));
 ((void(*)(UiPoint*,void*,void*))api[21])(&center,view,ui_sel(api,"center"));
 ((void(*)(UiTransform*,void*,void*))api[21])(&transform,view,ui_sel(api,"transform"));
 void*host=((void*(*)(const char*))api[6])("UIView");host=ui_msg(api,host,"alloc");host=ui_msg(api,host,"init");if(!host)return 0;
 ((void(*)(void*,void*,UiRect))api[4])(host,ui_sel(api,"setBounds:"),bounds);
 ((void(*)(void*,void*,UiTransform))api[4])(host,ui_sel(api,"setTransform:"),transform);
 ((void(*)(void*,void*,UiPoint))api[4])(host,ui_sel(api,"setCenter:"),center);
 ((void(*)(void*,void*,u32))api[4])(host,ui_sel(api,"setOpaque:"),0);
 ((void(*)(void*,void*,void*))api[4])(parent,ui_sel(api,"addSubview:"),host);
 ((void(*)(void*,void*,void*))api[4])(host,ui_sel(api,"addSubview:"),panel);
 ui[28]=(u32)host;return 1;
}
__attribute__((visibility("default"))) void rt_detach_panel(void**api,u32*ui){
 void*host=(void*)ui[28];ui[28]=0;if(host){ui_msg(api,host,"removeFromSuperview");ui_msg(api,host,"release");}
}
