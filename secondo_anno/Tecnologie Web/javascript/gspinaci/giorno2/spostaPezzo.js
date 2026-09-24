const BoardProto = {
  spostaPezzo(da, a) {
    let pezzo = this[da];
    if (pezzo === undefined || pezzo === null) {
      console.log('Il pezzo non esiste');
      return false;
    } else {
      this[a] = pezzo;
      this[da] = undefined;
      let fromElement = document.getElementById(da);
      let toElement = document.getElementById(a);

      let imgToTransfer = fromElement.querySelector('img');

      fromElement.innerHTML = '';

      if (imgToTransfer) {
        toElement.innerHTML = imgToTransfer.outerHTML;
      } else {
        toElement.innerHTML = PIECE_URLS[pezzo];
      }
      return true;
    }
  },
};

Object.setPrototypeOf(posizioni, BoardProto);
