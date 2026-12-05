/* Compatibility for the supplied Android spawner: real buttons, no screen grid. */
static int virtual_opcode(Context*c,Thread*t,Entry*e,u32 pc,u32 op){
 if(op!=0xddc&&op!=0xddd&&op!=0xde0&&op!=0xde2)return 0;
 u32*args=*(u32**)0x45895c;u32 dest=pc+2,after=dest;
 if(op==0xddc){write32(t->obj+20,(u32)e->code+after);((void(*)(void*,u32))0x11bbad)(t->obj,2);if(args[0]<32)c->shared[args[0]]=args[1];if(c->ui_state)c->ui_state[29]=c->shared[0];return 1;}
 int type;i32 value;if(!argument(e,&after,1,&type,&value))return 1;
 write32(t->obj+20,(u32)e->code+after);
 u32 count=op==0xde2?0:op==0xddd?1:2;
 if(count)((void(*)(void*,u32))0x11bbad)(t->obj,count);
 u32 result=0;
 if(op==0xddd)result=args[0]<32?c->shared[args[0]]:0;
 else if(op==0xde2)result=__atomic_exchange_n(&c->cancel_button,0,__ATOMIC_RELAXED)!=0;
 else if(args[0]>=1&&args[0]<=9){u32 bit=1u<<(args[0]-1);result=(__atomic_fetch_and(&c->virtual_buttons,~bit,__ATOMIC_RELAXED)&bit)!=0;}
 u32 next=read32(t->obj+20);args[0]=result;write32(t->obj+20,(u32)e->code+dest);((void(*)(void*,u32))0x11bdf5)(t->obj,1);write32(t->obj+20,next);return 1;
}
__attribute__((visibility("default"))) void rt_control_click(Context*c,u32 tag){
 if(!c)return;
 if(tag==904)__atomic_store_n(&c->cancel_button,1,__ATOMIC_RELAXED);
 else{u32 zone=tag==901?2:tag==902?5:tag==903?8:tag==905?4:tag==906?6:0;if(zone)__atomic_fetch_or(&c->virtual_buttons,1u<<(zone-1),__ATOMIC_RELAXED);}
}
static void control_frame(void**api,void*object,float x,float y,float width,float height){UiRect rect={{x,y},width,height};((void(*)(void*,void*,UiRect))api[4])(object,ui_sel(api,"setFrame:"),rect);}
__attribute__((visibility("default"))) void rt_controls_poll(Context*c,u32*ui){
 if(!c)return;int running=0;
 for(u32 j=0;j<ACTIVE;j++){i32 index=c->thread[j].file;if(index>=0&&index<(i32)c->count)running=1;}
 if(!running||!c->shared[0]||!rt_ui_active(c->api,ui)){
  if(c->controls_host){ui_msg(c->api,c->controls_host,"removeFromSuperview");ui_msg(c->api,c->controls_host,"release");c->controls_host=0;}
  if(!running){c->virtual_buttons=0;c->cancel_button=0;c->shared[0]=0;ui[29]=0;}return;
 }
 if(c->controls_host)return;void**api=c->api;
 void*panel=((void*(*)(const char*))api[6])("UIView");panel=ui_msg(api,panel,"alloc");panel=ui_msg(api,panel,"init");
 UiRect rect;((void(*)(UiRect*,void*,void*))api[21])(&rect,(void*)ui[7],ui_sel(api,"bounds"));
 control_frame(api,panel,(rect.width-720)*.5f,rect.height-80,720,60);
 void*color=((void*(*)(const char*))api[6])("UIColor");color=ui_msg(api,color,"blackColor");((void(*)(void*,void*,void*))api[4])(panel,ui_sel(api,"setBackgroundColor:"),color);
 static const char names[6][16]={"\xe2\x96\xb2","OK","\xe2\x96\xbc","Exit","\xe2\x97\x80","\xe2\x96\xb6"};
 for(u32 i=0;i<6;i++){
  void*button=((void*(*)(const char*))api[6])("UIButton");button=((void*(*)(void*,void*,u32))api[4])(button,ui_sel(api,"buttonWithType:"),1);
  control_frame(api,button,4+120*i,4,112,52);
  void*title=((void*(*)(const char*))api[6])("NSString");title=((void*(*)(void*,void*,const char*))api[4])(title,ui_sel(api,"stringWithUTF8String:"),names[i]);
  ((void(*)(void*,void*,void*,u32))api[4])(button,ui_sel(api,"setTitle:forState:"),title,0);
  ((void(*)(void*,void*,u32))api[4])(button,ui_sel(api,"setTag:"),901+i);
  ((void(*)(void*,void*,void*,void*,u32))api[4])(button,ui_sel(api,"addTarget:action:forControlEvents:"),(void*)ui[1],ui_sel(api,"press:"),64);
  ((void(*)(void*,void*,void*))api[4])(panel,ui_sel(api,"addSubview:"),button);
 }
 u32 saved=ui[28];ui[28]=0;if(rt_attach_panel(api,ui,panel))c->controls_host=(void*)ui[28];ui[28]=saved;ui_msg(api,panel,"release");
}

