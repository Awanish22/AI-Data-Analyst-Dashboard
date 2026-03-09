<?php
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;

// Route::post('/upload', function (Request $request) {
//     $file = $request->file('file');
//     $path = $file->store('uploads');

//     return response()->json(['path' => $path]);
// });
// Route::post('/upload', function (Request $request) {
//     $file = $request->file('file');

//     $response = Http::attach(
//         'file',
//         file_get_contents($file),
//         $file->getClientOriginalName()
//     )->post('http://127.0.0.1:8001/upload');

//     $data = $response->json();

//     // ✅ FORCE SAVE
//     session()->put('dataset', $data);
//     session()->save();

//     return $data;
// });

// Route::post('/chat', function (Request $request) {
//     return response()->json([
//         'reply' => 'AI response will come here'
//     ]);
// });
// Route::post('/chat', function (Request $request) {
//     $dataset = session('dataset');

//     if (!is_array($dataset)) {
//         $dataset = [];
//     }

//     $response = Http::post('http://127.0.0.1:8001/chat', [
//         'message' => $request->message,
//         'data' => (object) $dataset // 🔥 force dictionary
//     ]);

//     return $response->json();
// });

// use App\Http\Controllers\AiController;

// Route::middleware('web')->group(function () {

//     Route::post('/upload', [AiController::class, 'upload']);
//     Route::post('/chat', [AiController::class, 'chat']);

// });