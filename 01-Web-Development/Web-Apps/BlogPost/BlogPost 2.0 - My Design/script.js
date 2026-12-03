// ======================================
// script.js — Fixed controls + IndexedDB handling
// ======================================

let db;
let currentObjectURL = null; // track created blob URL so we can revoke it

// Open / create IndexedDB
const request = indexedDB.open("SoulNotesDB", 1);

request.onupgradeneeded = function (event) {
  db = event.target.result;
  if (!db.objectStoreNames.contains("mediaStore")) {
    db.createObjectStore("mediaStore", { keyPath: "id" });
  }
};

request.onsuccess = function (event) {
  db = event.target.result;
  displayBlogPosts();
};

request.onerror = function (event) {
  console.error("IndexedDB failed to open:", event);
};

// Elements
const postForm = document.getElementById("postForm");
const blogsList = document.getElementById("blogs");

const modal = document.getElementById("mediaModal");
const modalImage = document.getElementById("modalImage");
const modalVideo = document.getElementById("modalVideo");
const modalClose = document.getElementById("modalClose");

const controls = document.getElementById("videoControls");
const volumeSlider = document.getElementById("volumeSlider");
const playbackSelect = document.getElementById("playbackSelect");
const fullscreenBtn = document.getElementById("fullscreenBtn");

// Safety: ensure elements exist
if (!postForm || !blogsList || !modal || !modalImage || !modalVideo || !modalClose) {
  console.error("One or more required DOM elements are missing.");
}

// =========================
// Submit Post
// =========================
postForm.addEventListener("submit", function (e) {
  e.preventDefault();

  const title = document.getElementById("Title").value.trim();
  const description = document.getElementById("description").value.trim();
  const file = document.getElementById("fileUpload").files[0];

  if (!title || !description) return;

  const timestamp = new Date().toISOString();

  const blogPosts = JSON.parse(localStorage.getItem("blogPosts")) || [];
  blogPosts.push({
    title,
    description,
    timestamp,
    hasMedia: !!file
  });
  localStorage.setItem("blogPosts", JSON.stringify(blogPosts));

  if (file && db) {
    const reader = new FileReader();
    reader.onload = function () {
      // store raw array buffer + mime type
      const mediaData = {
        id: timestamp,
        blob: reader.result,
        type: file.type
      };
      const tx = db.transaction("mediaStore", "readwrite");
      tx.objectStore("mediaStore").put(mediaData);
      tx.oncomplete = () => {
        // update UI once stored
        displayBlogPosts();
      };
      tx.onerror = (ev) => {
        console.error("Failed to write media to IndexedDB:", ev);
      };
    };
    reader.onerror = function (ev) {
      console.error("FileReader error:", ev);
    };
    reader.readAsArrayBuffer(file);
  } else {
    // no media or DB not ready
    displayBlogPosts();
  }

  postForm.reset();
});

// =========================
// Display Posts
// =========================
function displayBlogPosts() {
  blogsList.innerHTML = "";

  const blogPosts = JSON.parse(localStorage.getItem("blogPosts")) || [];
  const posts = blogPosts.slice().reverse();

  posts.forEach((post) => {
    const el = document.createElement("div");
    el.className = "blog-post";

    const title = document.createElement("h3");
    title.textContent = post.title;

    const desc = document.createElement("p");
    desc.textContent = post.description;

    const time = document.createElement("p");
    time.style.color = "gray";
    time.style.fontSize = "0.9em";
    time.textContent = new Date(post.timestamp).toLocaleString();

    el.appendChild(title);
    el.appendChild(desc);
    el.appendChild(time);

    if (post.hasMedia) {
      const mediaIcon = document.createElement("span");
      mediaIcon.className = "media-icon";
      mediaIcon.textContent = "📎";
      mediaIcon.title = "Open media";
      mediaIcon.addEventListener("click", () => loadAndOpenMedia(post.timestamp));
      el.appendChild(mediaIcon);
    }

    const del = document.createElement("span");
    del.className = "delete-icon";
    del.textContent = "❌";
    del.title = "Delete post";
    del.addEventListener("click", () => deletePost(post.timestamp));
    el.appendChild(del);

    blogsList.appendChild(el);
  });
}

// =========================
// Delete Post
// =========================
function deletePost(timestamp) {
  let blogPosts = JSON.parse(localStorage.getItem("blogPosts")) || [];
  blogPosts = blogPosts.filter((p) => p.timestamp !== timestamp);
  localStorage.setItem("blogPosts", JSON.stringify(blogPosts));

  if (db) {
    const tx = db.transaction("mediaStore", "readwrite");
    tx.objectStore("mediaStore").delete(timestamp);
    tx.onerror = (ev) => console.error("Failed to delete media from IndexedDB:", ev);
  }

  // if the media currently open is the one deleted, close modal and revoke URL
  if (currentObjectURL && modal.classList.contains("open")) {
    closeModal();
  }

  displayBlogPosts();
}

// =========================
// Load media blob from IndexedDB, create URL, and open modal
// =========================
function loadAndOpenMedia(id) {
  if (!db) {
    console.error("IndexedDB not ready.");
    return;
  }

  const tx = db.transaction("mediaStore", "readonly");
  const store = tx.objectStore("mediaStore");
  const req = store.get(id);

  req.onsuccess = function () {
    const result = req.result;
    if (!result) {
      console.warn("No media found for id", id);
      return;
    }

    // revoke previous URL if any
    if (currentObjectURL) {
      URL.revokeObjectURL(currentObjectURL);
      currentObjectURL = null;
    }

    const blob = new Blob([result.blob], { type: result.type });
    const url = URL.createObjectURL(blob);
    currentObjectURL = url;

    openMedia(url, result.type);
  };

  req.onerror = function (ev) {
    console.error("Failed to read media from IndexedDB:", ev);
  };
}

// =========================
// Modal + custom controls
// =========================
function openMedia(url, type) {
  // reset UI
  controls.style.display = "none";
  modalImage.style.display = "none";
  modalVideo.style.display = "none";

  // if image
  if (type && type.startsWith("image")) {
    modalImage.src = url;
    modalImage.style.display = "block";
    // hide custom video controls
    controls.style.display = "none";
  } else {
    // video: assign src, load, and sync controls
    modalVideo.src = url;
    // make sure the native controls exist so the user can use them too
    modalVideo.controls = true;

    // apply UI control values to the video (coerce to Number)
    modalVideo.volume = Number(volumeSlider.value || 1);
    modalVideo.playbackRate = Number(playbackSelect.value || 1);

    modalVideo.style.display = "block";

    // call load to initialize media (important for audio tracks)
    try {
      modalVideo.load();
    } catch (err) {
      console.warn("modalVideo.load() failed:", err);
    }

    // show custom controls
    controls.style.display = "flex";
  }

  modal.classList.add("open");
  modal.setAttribute("aria-hidden", "false");
  modalClose.focus();

  // when modal closes (escape/click outside) we'll revoke URL in closeModal()
}

function closeModal() {
  modal.classList.remove("open");
  modal.setAttribute("aria-hidden", "true");

  try {
    modalVideo.pause();
  } catch (e) { /* ignore */ }

  // clear src and revoke url
  try {
    modalVideo.src = "";
    modalImage.src = "";
    if (currentObjectURL) {
      URL.revokeObjectURL(currentObjectURL);
      currentObjectURL = null;
    }
  } catch (e) { /* ignore */ }

  controls.style.display = "none";
}

modalClose.addEventListener("click", closeModal);

// click outside content closes
modal.addEventListener("click", (e) => {
  if (e.target === modal) closeModal();
});

// escape key closes
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && modal.classList.contains("open")) closeModal();
});

// =========================
// Custom Controls wiring
// =========================

// Volume slider -> set volume (coerce to Number)
volumeSlider.addEventListener("input", () => {
  try {
    modalVideo.volume = Number(volumeSlider.value);
  } catch (e) {
    console.warn("Failed to set volume:", e);
  }
});

// Playback rate select -> set playbackRate (coerce to Number)
playbackSelect.addEventListener("change", () => {
  try {
    modalVideo.playbackRate = Number(playbackSelect.value);
  } catch (e) {
    console.warn("Failed to set playbackRate:", e);
  }
});

// Fullscreen toggle: try entering fullscreen on the video element.
// if already fullscreen, this will just request again (browsers handle toggling separately)
fullscreenBtn.addEventListener("click", async () => {
  try {
    if (document.fullscreenElement) {
      await document.exitFullscreen();
      return;
    }
    if (modalVideo.requestFullscreen) {
      await modalVideo.requestFullscreen();
    } else if (modal.requestFullscreen) {
      await modal.requestFullscreen();
    } else {
      console.warn("Fullscreen API not supported on this element.");
    }
  } catch (err) {
    console.error("Fullscreen request failed:", err);
  }
});

// ensure UI reflects values when page first loads
(function initControlDefaults() {
  try {
    modalVideo.volume = Number(volumeSlider.value || 1);
    modalVideo.playbackRate = Number(playbackSelect.value || 1);
  } catch (e) { /* ignore */ }
})();

// initialize posts when db might already be open
window.addEventListener("load", () => {
  displayBlogPosts();
});
