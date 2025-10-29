
var grid = document.querySelector('.grid');
var pckry = new Packery( grid, {
  // options
  itemSelector: '.grid-item',
  gutter: '.gutter-sizer',
  percentPosition: true,
//   horizontal: true
});
pckry.layout();


document.querySelectorAll('.grid-item').forEach( function( item ) {
  item.addEventListener( 'click', function() {
    // change size of item by toggling gigante class
    returnToNormal()
    item.querySelector("div.metadata").classList.toggle("hidden");
    item.classList.toggle('grid-item-l');
    
    pckry.fit(item)
    // trigger layout
    pckry.shiftLayout();
  });
});

returnToNormal = (notItem) => {
  document.querySelectorAll('.grid-item-l').forEach( function( item ) {
    if (item === notItem) return;
    console.log('current big: ', item);
    item.classList.remove('grid-item-l');
  });
}