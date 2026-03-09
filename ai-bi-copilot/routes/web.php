<?php

use App\Http\Controllers\ProfileController;
use App\Http\Controllers\AiController;
use Illuminate\Foundation\Application;
use Illuminate\Support\Facades\Route;
use Inertia\Inertia;

Route::get('/', function () {
    return Inertia::render('Welcome', [
        'canLogin' => Route::has('login'),
        'canRegister' => Route::has('register'),
        'laravelVersion' => Application::VERSION,
        'phpVersion' => PHP_VERSION,
    ]);
});
Route::middleware(['auth'])->group(function () {

    Route::get('/dashboard', fn() => Inertia::render('Dashboard'))->name('dashboard');

    Route::get('/upload', fn() => Inertia::render('Upload'));
    Route::get('/chat', fn() => Inertia::render('Chat'));

    Route::post('/upload-file', [AiController::class, 'upload']);
    Route::post('/ask-ai', [AiController::class, 'chat']);

});

// Route::get('/dashboard', function () {
//     return Inertia::render('Dashboard');
// })->middleware(['auth', 'verified'])->name('dashboard');

// Route::middleware('auth')->group(function () {
//     Route::get('/profile', [ProfileController::class, 'edit'])->name('profile.edit');
//     Route::patch('/profile', [ProfileController::class, 'update'])->name('profile.update');
//     Route::delete('/profile', [ProfileController::class, 'destroy'])->name('profile.destroy');
// });

// Route::get('/upload', function () {
//     return Inertia::render('Upload');
// })->middleware(['auth']);

// Route::get('/chat', function () {
//     return Inertia::render('Chat');
// })->middleware(['auth']);

require __DIR__.'/auth.php';
