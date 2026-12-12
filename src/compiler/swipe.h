/* UIKit pan coordinates are measured in the game view, in points.
   Recognize before touch-up so reaching the bottom edge cannot lose the swipe. */
static unsigned cleo_swipe_step(unsigned*ui,float width,float height,unsigned state,float x,float y,float origin_x,float origin_y){
 if(!(width>100&&height>100)){ui[14]=0;return 0;}
 float center=width*.5f,edge=height*.06f;
 if(edge<24)edge=24;if(edge>48)edge=48;
 if(state==1){
  ui[19]++;
  ui[14]=(origin_x>=center-width*.12f&&origin_x<=center+width*.12f&&origin_y>=-2&&origin_y<=edge);
  *(float*)&ui[15]=origin_y;
 }
 if((state==1||state==2||state==3)&&ui[14]==1){
  if(!(x>=center-width*.16f&&x<=center+width*.16f&&y>=*(float*)&ui[15]-16))ui[14]=0;
  else if(y>=height-edge&&y-*(float*)&ui[15]>=height-edge*2){
   ui[14]=2;ui[17]++;return 1;
  }
 }
 if(state>=3){if(state==3&&ui[14]!=2)ui[16]++;ui[14]=0;}
 return 0;
}
